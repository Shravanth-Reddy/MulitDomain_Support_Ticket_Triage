r"""
test_main.py: checks the terminal command (main.py) against tests written BEFORE coding.

Uses a PRETEND agent (no Gemini calls), so it is free and takes a second.
The real agent is tested by test_decide.py and test_write.py.

Run it with:  .venv\Scripts\python.exe code\test_main.py
"""

import csv
import tempfile
from pathlib import Path

import main

PROJECT = Path(__file__).resolve().parent.parent
SAMPLE = PROJECT / "support_tickets" / "sample_support_tickets.csv"
passed, total = 0, 0


def check(name, condition, detail=""):
    global passed, total
    total += 1
    passed += bool(condition)
    print(("PASS" if condition else "FAIL"), name, detail)


calls = []


def fake_triage(ticket):
    """Pretend agent: records the call and returns a fixed row."""
    calls.append(ticket["issue"])
    if "Iron Man" in ticket["issue"]:
        raise RuntimeError("pretend crash")
    row = {"issue": ticket["issue"], "subject": ticket["subject"], "company": ticket["company"],
           "response": "pretend reply", "product_area": "screen", "status": "replied",
           "request_type": "product_issue", "justification": "pretend"}
    return row, {}


main.triage = fake_triage

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "output.csv"
    progress = Path(tmp) / "progress.json"

    main.run(SAMPLE, out, progress_file=progress)
    with open(out, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)
    with open(SAMPLE, encoding="utf-8", newline="") as f:
        inputs = list(csv.DictReader(f))

    print("=== Part M: terminal command ===")
    check("M1 header is exactly the 8 columns of the template output.csv",
          header == ["issue", "subject", "company", "response", "product_area", "status",
                     "request_type", "justification"], f"(got {header})")
    check("M2 one output row per input ticket", len(rows) == len(inputs), f"({len(rows)} vs {len(inputs)})")
    check("M3 same order, ticket text kept (including line breaks)",
          all(r[0] == i["Issue"].strip() for r, i in zip(rows, inputs)))
    check("M4 status and request_type only use allowed values",
          all(r[5] in ("replied", "escalated") and
              r[6] in ("product_issue", "feature_request", "bug", "invalid") for r in rows))

    crashed = [r for r in rows if "Iron Man" in r[0]]
    check("M5 a ticket that crashes gets a safe 'escalated' row and the run continues",
          len(crashed) == 1 and crashed[0][5] == "escalated" and len(rows) == len(inputs),
          f"({crashed[0][5] if crashed else 'missing'})")

    first_calls = len(calls)
    calls.clear()
    main.run(SAMPLE, out, progress_file=progress)
    check("M6 second run reuses saved results: only the crashed ticket is tried again",
          len(calls) == 1 and "Iron Man" in calls[0], f"(agent called {len(calls)} times, first run {first_calls})")

    calls.clear()
    main.run(SAMPLE, out, progress_file=progress, fresh=True)
    check("M7 --fresh ignores saved results", len(calls) == len(inputs), f"(agent called {len(calls)} times)")

    calls.clear()
    out2 = Path(tmp) / "few.csv"
    main.run(SAMPLE, out2, progress_file=Path(tmp) / "p2.json", limit=3)
    with open(out2, encoding="utf-8", newline="") as f:
        n = len(list(csv.reader(f))) - 1
    check("M8 --limit 3 handles only the first 3 tickets", len(calls) == 3 and n == 3, f"({len(calls)} calls, {n} rows)")

    bad = main.validate([{"status": "maybe", "request_type": "bug", "issue": "x", "response": ""}])
    check("M9 the self-check catches a wrong value and an empty reply", len(bad) == 2, f"({bad})")

print(f"\n{passed} of {total} tests passed")
