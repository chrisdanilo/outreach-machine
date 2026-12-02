#!/usr/bin/env python3
"""claims.py — per-run claims for the research steps (Chris 2026-11-18: "run the supply run while also running the night run").

A night run and a supply run may now work at the same moment (lock.py: two lanes). Their pickers must never hand the same
organization or source to two helpers, or both runs read the same site, spend Apollo credits on the same people and race to
write the same decision. The rule mirrors draft.py's claimed_elsewhere (2026-11-17):

  A run CLAIMS every org (qualify, people) or source (discover) in its batch files from the moment `next` writes them until
  the run is clearly finished: every batch ingested AND the master list rebuilt after that — or the run goes quiet for
  settings claims.hours (default 12). Another run's `next` skips what is claimed. Rehearsal and test runs claim nothing, and a
  run never blocks itself.

  python3 claims.py <step>          prints what is claimed right now for discover | qualify | people (one line per run)
"""
import json, os, sys, time
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "orchestrator")); import paths

KEY = {"discover": "ids", "qualify": "orgs", "people": "orgs"}     # what a batch lists in that step's state.json

def hours():
    try: return float((paths.settings().get("claims") or {}).get("hours", 12))
    except Exception: return 12.0

def _rj(p):
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return None

def claimed(step, me=None, now=None):
    """{id: run} for every org/source another open run of this step is working on right now."""
    now = now or time.time(); root = paths.runs(step); out = {}
    if not os.path.isdir(root): return out
    try: built = os.path.getmtime(paths.ORGS)
    except OSError: built = 0
    key = KEY[step]; horizon = hours() * 3600
    for name in sorted(os.listdir(root)):
        if name == me or name.startswith(("rehearsal", "test")): continue
        sp = os.path.join(root, name, "state.json")
        if not os.path.exists(sp): continue
        try: age = now - os.path.getmtime(sp)
        except OSError: continue
        if age > horizon: continue                                   # quiet too long: a dead run claims nothing
        st = _rj(sp) or {}
        batches = st.get("batches") or []
        if batches and all(b.get("status") == "ingested" for b in batches) and os.path.getmtime(sp) <= built: continue   # finished AND in the master list
        for b in batches:
            for i in b.get(key) or []: out.setdefault(i, name)
    return out

if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else "qualify"
    c = claimed(step); byrun = {}
    for i, r in c.items(): byrun.setdefault(r, []).append(i)
    print("%s: %d claimed by %d run(s) (horizon %.0f h)" % (step, len(c), len(byrun), hours()))
    for r, ids in sorted(byrun.items()): print("  %s  %d  e.g. %s" % (r, len(ids), ", ".join(ids[:3])))
