#!/usr/bin/env python3
"""ooo_events.py -- conferences named in auto-replies become discovery sources (Chris 2026-11-23).

Chris: "Many of the auto-replies are saying that they are OOO for a conference event. Review all the auto-replies for those
conference details and then add them to the list for the Machine's discovery phase ... I want it to be part of the machine's
regular cadence."

Deterministic bookkeeping only; the AI reads the one auto-reply and copies what it says. Nothing here sends, drafts or labels.

  python3 ooo_events.py scan --slot D     after the night's inbox read: lists every auto-reply saved under
                                          1_Read-the-Inbox/runs/gmail/D/ that mentions an event word (conference, summit,
                                          institute, symposium, convening, annual meeting, training, retreat) and has not
                                          been handled yet, and prints the orders for each (one get_message + one record).
  python3 ooo_events.py ingest FILE       FILE = JSON lines, one per candidate:
                                          {"message_id","thread_id","sender","event_name" (exactly as written, or null when the
                                           reply names no event),"event_dates","event_location","quote","raw"}
                                          raw = path of the PLAIN_TEXT read saved verbatim. The quote and the event name must be
                                          IN that file (checked) -- an invented event is refused. Named events are appended to
                                          2_Discover/ledgers/inbox-events.jsonl; every candidate is marked handled.
  python3 ooo_events.py stats

discover.py build-sources turns each named event into one `query` source (id ooo:<slug>), so the next discovery pass looks the
event up, finds its organizer and lists it like any other find. Colorado events are never added (Rulebook D).
"""
import argparse, datetime, glob, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "orchestrator")); import paths
import seqrules

ENG = paths.ROOT
EVENTS = os.path.join(paths.ledgers("discover"), "inbox-events.jsonl")      # named events (read by discover.py build-sources)
SEEN = os.path.join(paths.ledgers("read"), "ooo-seen.jsonl")                # every auto-reply already handled (event or not)
RAW = os.path.join(paths.ledgers("read"), "ooo-raw")
ME = "chris@chrisdanilo.com"
EVENT_WORD = re.compile(r"\b(conference|conferences|summit|institute|symposium|convening|convention|annual meeting|training|retreat|"
                        r"professional development|expo|forum)\b", re.I)
AUTO_BODY = re.compile(r"\b(out of (the )?office|away from (the|my) office|limited access to e-?mail|auto(matic)?[- ]?reply|"
                       r"currently (away|out)|will (return|be back|respond)|slow(er)? to respond|delayed response)\b", re.I)
COLORADO = re.compile(r"\bcolorado\b|\bdenver\b|,\s*CO\b", re.I)


def jl(p): return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if os.path.exists(p) else []
def ajl(p, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
def slug(s): return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")[:80]
def squash(s): return re.sub(r"\s+", " ", (s or "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')).strip().lower()


def is_auto(m):
    subj, snip = m.get("subject") or "", m.get("snippet") or ""
    core = re.sub(r"^\s*((re|fw|fwd)\s*:\s*)+", "", subj, flags=re.I)
    return bool(seqrules.AUTO_SUBJ.match(core) or seqrules.AUTO_SUBJ.match(subj) or AUTO_BODY.search(snip[:400]) and not re.match(r"^\s*re\s*:", subj, re.I)
                or AUTO_BODY.search(subj))


def candidates(slot):
    seen = {r["message_id"] for r in jl(SEEN)}
    out = []
    for f in sorted(glob.glob(os.path.join(paths.GMAIL_RAW, slot, "thread_*.json"))):
        try: d = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        for m in d.get("messages") or []:
            if (m.get("sender") or "").lower() == ME or m.get("id") in seen: continue
            if not is_auto(m): continue
            # the sender's own words only: the snippet plus the part of the subject before Chris's own subject line ("Question about PD/Training at …")
            text = "%s %s" % (re.split(r"(?i)\b(re\s*:|question about)", m.get("subject") or "")[0], m.get("snippet") or "")
            if not EVENT_WORD.search(text): continue
            out.append({"message_id": m["id"], "thread_id": m.get("threadId") or d.get("id"), "sender": m.get("sender"),
                        "date": (m.get("date") or "")[:10], "subject": (m.get("subject") or "")[:120], "snippet": (m.get("snippet") or "")[:220]})
    return out


def scan(a):
    c = candidates(a.slot)
    if not c:
        print("OOO EVENTS: none — no unhandled auto-reply in runs/gmail/%s mentions an event. Nothing to do." % a.slot); return 0
    inp = os.path.join(paths.GMAIL_RAW, a.slot, "ooo-events-in.jsonl")
    print("OOO EVENTS: %d auto-repl%s mention an event word. For EACH line below:" % (len(c), "y" if len(c) == 1 else "ies"))
    print("  1) get_message(messageId, messageFormat PLAIN_TEXT) -> save VERBATIM as %s/message_<message_id>.json" % RAW)
    print("  2) append ONE JSON line to %s : {\"message_id\",\"thread_id\",\"sender\",\"event_name\",\"event_dates\",\"event_location\",\"quote\",\"raw\"}" % inp)
    print("     event_name = the event's name EXACTLY as the reply writes it; null when it names none (\"at a conference\"). event_dates /")
    print("     event_location = as written, or null. quote = the sentence that mentions the event, copied exactly. raw = the saved file's path.")
    print("     Never look the event up, never add a detail the reply does not state.")
    print("  3) then: python3 1_Read-the-Inbox/programfiles/ooo_events.py ingest %s" % inp)
    for r in c:
        print("  CANDIDATE message %s · thread %s · %s · %s · \"%s\"" % (r["message_id"], r["thread_id"], r["sender"], r["date"], r["snippet"]))
    return 0


def ingest(a):
    rows = jl(a.file)
    seen = {r["message_id"] for r in jl(SEEN)}
    have = {(e.get("slug"), e.get("message_id")) for e in jl(EVENTS)}
    bad, ev, sn = [], [], []
    today = datetime.date.today().isoformat()
    for r in rows:
        mid = r.get("message_id")
        if not mid or not r.get("sender"): bad.append("%s: message_id and sender are required" % mid); continue
        if mid in seen: continue
        name = (r.get("event_name") or "").strip() or None
        if name:
            raw = r.get("raw")
            if not raw or not os.path.exists(raw): bad.append("%s: raw file missing (%s)" % (mid, raw)); continue
            text = squash(open(raw, encoding="utf-8", errors="replace").read().replace("\\n", " ").replace("\\r", " ").replace('\\"', '"'))
            if squash(r.get("quote")) not in text or not r.get("quote"): bad.append("%s: the quote is not in the saved message" % mid); continue
            if squash(name) not in text: bad.append("%s: event_name \"%s\" is not in the saved message" % (mid, name)); continue
            if COLORADO.search("%s %s" % (name, r.get("event_location") or "")):
                sn.append({"message_id": mid, "date": today, "result": "colorado event, never added"}); continue
            if (slug(name), mid) not in have:
                ev.append({"slug": slug(name), "event_name": name, "event_dates": r.get("event_dates"), "event_location": r.get("event_location"),
                           "quote": r["quote"], "sender": r["sender"].lower(), "sender_domain": r["sender"].lower().split("@")[-1],
                           "thread_id": r.get("thread_id"), "message_id": mid, "added": today, "origin": "auto-reply (night inbox read)"})
            sn.append({"message_id": mid, "date": today, "result": "event: " + name})
        else:
            sn.append({"message_id": mid, "date": today, "result": "no named event"})
    if bad:
        print("FAIL CLOSED: %d record(s) refused; nothing was written. Fix them and run ingest again:" % len(bad))
        for b in bad: print("  " + b)
        return 3
    ajl(EVENTS, ev); ajl(SEEN, sn)
    print("OOO EVENTS INGESTED: %d named event record(s) added to %s · %d auto-repl%s marked handled. discover.py build-sources turns them into sources."
          % (len(ev), os.path.relpath(EVENTS, ENG), len(sn), "y" if len(sn) == 1 else "ies"))
    return 0


def stats(a):
    e = jl(EVENTS)
    print("inbox-events: %d record(s), %d distinct event(s) · auto-replies handled: %d" % (len(e), len({x["slug"] for x in e}), len(jl(SEEN))))
    for s in sorted({x["slug"] for x in e}):
        xs = [x for x in e if x["slug"] == s]
        print("  %s — %d sender(s): %s" % (xs[0]["event_name"], len(xs), ", ".join(sorted({x["sender_domain"] for x in xs}))))
    return 0


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["scan", "ingest", "stats"]); ap.add_argument("file", nargs="?"); ap.add_argument("--slot")
    a = ap.parse_args()
    if a.cmd == "scan" and not a.slot: sys.exit("scan needs --slot D")
    if a.cmd == "ingest" and not a.file: sys.exit("ingest needs FILE")
    sys.exit({"scan": scan, "ingest": ingest, "stats": stats}[a.cmd](a))


if __name__ == "__main__":
    main()
