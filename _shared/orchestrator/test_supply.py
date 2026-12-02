#!/usr/bin/env python3
"""test_supply.py -- the SUPPLY RUN (Chris 2026-11-08; parallel lanes 2026-11-18): sequencing (discover → qualify → events → people → shelf),
its own caps in every order line, OM-2 first, the events step skipped (retired), the Apollo credit check and per-run ceiling, the HARD STOP
(steps skipped and reported, shelf still measured), the daytime time box (start + manual_hours), NO refusal at any hour, its OWN lock lane
(a night run and a supply run run side by side; a second supply run yields; a step nests under whichever umbrella is at that step — or both),
per-run CLAIMS (claims.py), crash/resume, and that no order line ever mentions a draft, a label, Zapier or a send.
Scratch root (OUTREACH_ROOT); nothing live is touched."""
import json, os, re, shutil, subprocess, sys, tempfile, time
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "orchestrator")); import paths
T = tempfile.mkdtemp(prefix="supplytest-"); TE = T
os.makedirs(os.path.join(TE, "_shared", "master")); os.makedirs(os.path.join(TE, "_shared", "orchestrator", "night"))
shutil.copy(paths.SETTINGS, os.path.join(TE, "_shared", "master"))
os.environ["OUTREACH_ROOT"] = TE
S = json.load(open(paths.SETTINGS)); CAPS = S["supply"]["caps"]; MH = S["supply"].get("manual_hours", 6)
LOCK = os.path.join(TE, "_shared", "orchestrator", ".outreach-lock"); SLOCK = os.path.join(TE, "_shared", "orchestrator", ".outreach-supply-lock"); MET = os.path.join(T, "metrics.json")
SUP = os.path.join(TE, "_shared", "orchestrator", "supply"); NCUR = os.path.join(TE, "_shared", "orchestrator", "night", "current.json")
json.dump({"supply": {"due_sources": 599, "machines": {m: {"draft_eligible": 3, "people_pool": 40, "qualify_pool": 500} for m in ("OM-1", "OM-2")}}, "pass_counts": {}, "orgs": 3000}, open(MET, "w"))
ok = fail = 0
def run(args, now=None, mod="supply"):
    env = dict(os.environ); env.pop("SUPPLYRUN_NOW", None); env["NIGHTRUN_METRICS"] = MET
    if now: env["SUPPLYRUN_NOW"] = now
    exe = os.path.join(os.path.dirname(os.path.abspath(__file__)), "supplyrun.py") if mod == "supply" else paths.LOCK_PY
    r = subprocess.run([sys.executable, exe] + args, capture_output=True, text=True, env=env)
    return r.returncode, r.stdout + r.stderr
def check(name, cond, info=""):
    global ok, fail
    if cond: ok += 1; print("PASS", name)
    else: fail += 1; print("FAIL", name, "::", info[:600])
def holder(p):
    try: return json.load(open(p)).get("holder")
    except Exception: return None
def reset():
    if os.path.exists(SUP): shutil.rmtree(SUP)
    json.dump({"holder": None}, open(LOCK, "w")); json.dump({"holder": None}, open(SLOCK, "w"))
    if os.path.exists(NCUR): os.remove(NCUR)
def night_alive(step="draft"):
    json.dump({"holder": "night-run", "fire": "2026-11-08", "started": time.time(), "heartbeat": time.time(), "started_iso": "x"}, open(LOCK, "w"))
    json.dump({"run": "2026-11-08", "status": "running", "step": step, "step_holder": step}, open(NCUR, "w"))
FORBIDDEN = re.compile(r"draft|label|zapier|send_|reply_to|sendlist", re.I)

N1 = "2026-11-09T01:00:00-07:00"
reset()
rc, o = run(["start"], N1); check("start at 1 AM acquires the SUPPLY lane as supply-run with a 04:30 hard stop", rc == 0 and "ACQUIRED by supply-run" in o and "hard stop 04:30" in o and "night start" in o and "supply-2026-11-09" in o, o)
check("the supply lane holds it; the main lane stays free for the night run", holder(SLOCK) == "supply-run" and not holder(LOCK), "%s / %s" % (holder(SLOCK), holder(LOCK)))
rc, o = run(["start"], N1); check("a second supply start while alive YIELDS", rc == 2 and "YIELD" in o, o)
rc, o = run(["next"], N1); check("step 1 DISCOVER carries this run's caps (OM-2 only while the override stands)", "STEP 1/5 · DISCOVER" in o and "--run supply-2026-11-09 --machines OM-2 --sources %d --branches %d --searches %d" % (CAPS["discover_sources"], CAPS["discover_branches"], CAPS["discover_searches"]) in o, o)
check("no discover order mentions drafting, labels, Zapier or sending", not FORBIDDEN.search(o.replace("Do not run its REPORT step", "")), o)
rc, o = run(["acquire", "discover"], mod="lock"); check("the current step nests inside the supply lane", rc == 0 and "ACQUIRED-NESTED" in o and "supply-run" in o, o)
rc, o = run(["acquire", "qualify"], mod="lock"); check("a different step does NOT nest (yields to the live supply run)", rc == 2 and "HELD BY supply-run" in o, o)
rc, o = run(["acquire", "night-run", "--exclusive"], mod="lock"); check("a NIGHT RUN ACQUIRES while the supply run is alive (own lanes, 2026-11-18)", rc == 0 and "ACQUIRED by night-run" in o and holder(LOCK) == "night-run" and holder(SLOCK) == "supply-run", o)
json.dump({"run": "2026-11-09", "status": "running", "step": "discover", "step_holder": "discover"}, open(NCUR, "w"))
rc, o = run(["acquire", "discover"], mod="lock"); check("both umbrellas at DISCOVER: the step still nests (under one of them)", rc == 0 and "ACQUIRED-NESTED" in o, o)
rc, o = run(["release", "discover"], mod="lock"); check("step release is nested (both umbrella locks kept)", "RELEASED-NESTED" in o and holder(LOCK) == "night-run" and holder(SLOCK) == "supply-run", o)
rc, o = run(["status"], mod="lock"); check("status shows both lanes", "HELD BY night-run" in o and "supply lane: HELD BY supply-run" in o, o)
rc, o = run(["release", "night-run"], mod="lock"); check("the night run releases its own lane only", "RELEASED by night-run" in o and not holder(LOCK) and holder(SLOCK) == "supply-run", o); os.remove(NCUR)
rc, o = run(["acquire", "send"], mod="lock"); check("the 7 AM send lock is independent of both lanes", rc == 0 and holder(SLOCK) == "supply-run", o); run(["release", "send"], mod="lock")
rc, o = run(["done", "--step", "qualify", "--status", "ok"], N1); check("checkpointing a step that is not current fails closed", rc != 0 and "FAIL CLOSED" in o, o)
run(["done", "--step", "discover", "--status", "ok", "--note", "11 batches"], N1)
rc, o = run(["next"], N1); check("step 2 QUALIFY with its cap, every machine, OM-2 first", "STEP 2/5 · QUALIFY" in o and "--run supply-2026-11-09 --cap %d --prefer OM-2" % CAPS["qualify"] in o and "--machines" not in o, o)
check("the parallel-run guidance is in every step's orders", "PARALLEL RUNS" in o and "Firecrawl first" in o, o)
# crash mid-qualify: supply lane quiet 3 h; a new start resumes at QUALIFY
l = json.load(open(SLOCK)); l["started"] = l["heartbeat"] = time.time() - 3 * 3600; json.dump(l, open(SLOCK, "w"))
rc, o = run(["start"], "2026-11-09T01:40:00-07:00"); check("after a crash a new start RESUMES the same run", rc == 0 and "RESUMED" in o and "supply-2026-11-09 " in o, o)
rc, o = run(["next"], "2026-11-09T01:41:00-07:00"); check("resume continues at QUALIFY (discover not redone)", "STEP 2/5 · QUALIFY" in o, o)
run(["done", "--step", "qualify", "--status", "ok"], N1)
rc, o = run(["next"], N1); check("step 3 EVENTS is skipped (retired 2026-11-09), with the reason", "EVENTS skipped" in o and "retired 2026-11-09" in o, o)
rc, o = run(["next"], N1); check("before PEOPLE it asks for the Apollo credit check", "CREDIT CHECK" in o, o)
rc, o = run(["credits", "--remaining", "3000"], N1); check("credits above the floor → OK", "CREDITS OK" in o, o)
rc, o = run(["next"], N1); check("step 4 PEOPLE with its cap, both machines, no --night, and this run's own Apollo ceiling", "STEP 4/5 · PEOPLE" in o and "--run supply-2026-11-09 --machine OM-1,OM-2 --cap %d" % CAPS["people"] in o and "--night" not in o and "at most %d paid Apollo calls" % CAPS["apollo_credits"] in o, o)
run(["done", "--step", "people", "--status", "partial", "--note", "26 ready / 14 held"], N1)
rc, o = run(["next"], N1); check("step 5 SHELF: rebuild then measure", "STEP 5/5 · SHELF" in o and "build_master.py" in o and "supplyrun.py shelf" in o, o)
rc, o = run(["shelf"], N1); check("shelf prints the table and writes shelf-latest.json", "Ready to draft" in o and os.path.exists(os.path.join(SUP, "shelf-latest.json")) and json.load(open(os.path.join(SUP, "shelf-latest.json")))["run"] == "supply-2026-11-09", o)
run(["done", "--step", "shelf", "--status", "ok"], N1)
rc, o = run(["next"], N1); check("then ALL STEPS DONE", "ALL STEPS DONE" in o, o)
rc, o = run(["finish"], N1); check("finish releases the supply lane and reports the skipped step", "RELEASED by supply-run" in o and not holder(SLOCK) and "events (" in o, o)
tx = open(os.path.join(SUP, "runs", "supply-2026-11-09", "timing.md")).read()
check("timing file has every step and the shelf", "| discover |" in tx and "| people |" in tx and "Shelf at the end" in tx, tx[:800])
rc, o = run(["start"], "2026-11-09T02:30:00-07:00"); check("a second start on a finished day opens supply-<date>-2", rc == 0 and "supply-2026-11-09-2" in o, o); run(["finish"])

# HARD STOP: started 01:00, clock passes 04:30 during qualify → people/events skipped, shelf still measured
reset(); run(["start"], N1); run(["next"], N1); run(["done", "--step", "discover", "--status", "ok"], N1); run(["next"], N1)
rc, o = run(["done", "--step", "qualify", "--status", "partial", "--note", "ran out of time"], "2026-11-09T04:35:00-07:00")
rc, o = run(["next"], "2026-11-09T04:35:00-07:00"); check("past the hard stop: EVENTS skipped with the hard-stop reason", "HARD STOP" in o and "EVENTS skipped" in o, o)
rc, o = run(["next"], "2026-11-09T04:36:00-07:00"); check("past the hard stop: PEOPLE skipped too (no credit check asked)", "HARD STOP" in o and "PEOPLE skipped" in o and "CREDIT CHECK" not in o, o)
rc, o = run(["next"], "2026-11-09T04:37:00-07:00"); check("the SHELF step still runs after the hard stop", "STEP 5/5 · SHELF" in o, o)
run(["shelf"], N1); run(["done", "--step", "shelf", "--status", "ok"], N1); rc, o = run(["finish"], N1); check("finish lists both skipped steps", "events (" in o and "people (" in o, o)

# Apollo floor
reset(); run(["start"], N1)
for s_ in ("discover", "qualify"): run(["next"], N1); run(["done", "--step", s_, "--status", "ok"], N1)
run(["next"], N1); run(["next"], N1); rc, o = run(["credits", "--remaining", "100"], N1); check("credits below the floor → people skipped, reported", "APOLLO FLOOR" in o, o)
rc, o = run(["next"], N1); check("people skipped after the floor", "PEOPLE skipped" in o, o); run(["finish"], N1)

# daytime / evening starts by hand (2026-11-18): time box = start + manual_hours; never refused
reset(); rc, o = run(["start"], "2026-11-09T14:00:00-07:00"); check("a 14:00 start gets the %sh time box (hard stop %02d:00)" % (MH, (14 + MH) % 24), rc == 0 and "hard stop %02d:00" % ((14 + MH) % 24) in o and "manual start" in o, o); run(["finish"], N1)
reset(); rc, o = run(["start"], "2026-11-09T20:00:00-07:00"); check("a 20:00 start is NOT refused any more (time box into the night)", rc == 0 and "REFUSED" not in o and holder(SLOCK) == "supply-run", o); run(["finish"], N1)
reset(); rc, o = run(["start"], "2026-11-09T22:30:00-07:00"); check("a 22:30 start runs too", rc == 0 and "hard stop 04:30" in o and "manual start" in o, o); run(["finish"], N1)
# a live night run → the supply run starts beside it
reset(); night_alive("draft")
rc, o = run(["start"], N1); check("starts BESIDE a live night run and says so", rc == 0 and "A NIGHT RUN IS ALIVE" in o and holder(LOCK) == "night-run" and holder(SLOCK) == "supply-run", o)
rc, o = run(["next"], N1); rc, o = run(["acquire", "discover"], mod="lock"); check("supply at DISCOVER, night at DRAFT: discover nests under the supply run", rc == 0 and "ACQUIRED-NESTED" in o and "inside supply-run" in o, o)
rc, o = run(["acquire", "draft"], mod="lock"); check("and draft nests under the night run", rc == 0 and "ACQUIRED-NESTED" in o and "inside night-run" in o, o)
rc, o = run(["acquire", "people"], mod="lock"); check("a step neither run is at still yields", rc == 2, o)
run(["finish"], N1)

# CLAIMS (claims.py): another open run's orgs are skipped; own run, old runs and finished-and-rebuilt runs claim nothing
import importlib; importlib.reload(paths); claims = importlib.import_module("claims")   # paths was imported before OUTREACH_ROOT was set: point it at the scratch root
QR = os.path.join(TE, "3_Qualify", "runs"); os.makedirs(QR); open(os.path.join(TE, "_shared", "master", "orgs.jsonl"), "w").write("")
def mkrun(name, orgs, status="pending", age_s=0):
    d = os.path.join(QR, name); os.makedirs(d, exist_ok=True); p = os.path.join(d, "state.json")
    json.dump({"run": name, "batches": [{"k": 1, "orgs": orgs, "status": status}]}, open(p, "w")); os.utime(p, (time.time() - age_s, time.time() - age_s))
mkrun("night-2026-11-18-p1", ["org:a", "org:b"]); mkrun("supply-2026-11-18", ["org:c"]); mkrun("supply-2026-11-01", ["org:old"], age_s=48 * 3600)
mkrun("rehearsal-x", ["org:reh"]); mkrun("2026-11-17", ["org:done"], status="ingested", age_s=600)
c = claims.claimed("qualify", me="supply-2026-11-18")
check("claims: the other open run's orgs are claimed, mine are not", set(c) >= {"org:a", "org:b"} and "org:c" not in c and c["org:a"].startswith("night-"), str(c))
check("claims: a run quiet for 48 h and a rehearsal claim nothing", "org:old" not in c and "org:reh" not in c, str(c))
check("claims: a fully ingested run whose state is older than the master rebuild claims nothing", "org:done" not in c, str(c))
mkrun("2026-11-17b", ["org:fresh"], status="ingested"); c = claims.claimed("qualify")
check("claims: ingested but not yet rebuilt into the master list still claims (window between ingest and rebuild)", "org:fresh" in c, str(c))
print("\n%d passed, %d failed" % (ok, fail)); shutil.rmtree(T, ignore_errors=True); sys.exit(1 if fail else 0)
