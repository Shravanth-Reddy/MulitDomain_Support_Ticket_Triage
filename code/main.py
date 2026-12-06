r"""
main.py: the terminal command. Runs the agent on a whole CSV file of tickets.

    .venv\Scripts\python.exe code\main.py                      # support_tickets.csv -> output.csv
    .venv\Scripts\python.exe code\main.py --limit 3            # only the first 3 tickets (a quick try)
    .venv\Scripts\python.exe code\main.py --input support_tickets\sample_support_tickets.csv --output sample_output.csv
    .venv\Scripts\python.exe code\main.py --fresh              # ignore saved progress, redo every ticket

What it does, for each ticket in order:
  1. read it            (reader.py)
  2. run the agent      (agent.py: understand -> safety -> look up -> decide -> write)
  3. save the row       output.csv is rewritten after EVERY ticket, and the result is kept in
                        cache/progress.json, so a stopped run (internet, Google's limits) can be
                        started again and skips the tickets already done (D44).
If the agent crashes on one ticket, that ticket gets a safe "escalated" row and the run goes on (D45).
At the end the output is checked: right columns, allowed values, one row per ticket (D46).
"""

import argparse
import csv
import hashlib
import json
import sys
import time
from pathlib import Path

from agent import triage
from reader import load_tickets
from write import ESCALATED_REPLY

PROJECT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT / "support_tickets" / "support_tickets.csv"
DEFAULT_OUTPUT = PROJECT / "support_tickets" / "output.csv"
DEFAULT_PROGRESS = PROJECT / "cache" / "progress.json"

COLUMNS = ["issue", "subject", "company", "response", "product_area", "status", "request_type", "justification"]
STATUSES = {"replied", "escalated"}
REQUEST_TYPES = {"product_issue", "feature_request", "bug", "invalid"}


def ticket_key(ticket: dict) -> str:
    """A fingerprint of the ticket's text: same ticket -> same key, any change -> new key."""
    text = f"{ticket['company']}\n{ticket['subject']}\n{ticket['issue']}"
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def error_row(ticket: dict, error: Exception) -> dict:
    """D45: when something breaks, hand the ticket to a human rather than guess."""
    return {"issue": ticket["issue"], "subject": ticket["subject"], "company": ticket["company"],
            "response": ESCALATED_REPLY, "product_area": "", "status": "escalated",
            "request_type": "product_issue",
            "justification": f"Escalated: the agent hit an error on this ticket ({type(error).__name__}), "
                             f"so it was passed to a human instead of guessing."}


def validate(rows: list[dict]) -> list[str]:
    """D46: check every row before we call the run finished."""
    problems = []
    for n, row in enumerate(rows, 1):
        if row.get("status") not in STATUSES:
            problems.append(f"row {n}: status {row.get('status')!r} is not allowed")
        if row.get("request_type") not in REQUEST_TYPES:
            problems.append(f"row {n}: request_type {row.get('request_type')!r} is not allowed")
        if not (row.get("response") or "").strip():
            problems.append(f"row {n}: empty response")
    return problems


def write_csv(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows({c: row.get(c, "") for c in COLUMNS} for row in rows)
    tmp.replace(path)     # swap in the new file in one step, so output.csv is never half-written


def run(input_csv: Path, output_csv: Path, progress_file: Path = DEFAULT_PROGRESS,
        limit: int | None = None, fresh: bool = False) -> list[dict]:
    tickets = load_tickets(input_csv)
    if limit:
        tickets = tickets[:limit]

    saved = {}
    if progress_file.exists() and not fresh:
        saved = json.loads(progress_file.read_text(encoding="utf-8"))

    rows, start = [], time.time()
    print(f"Triage {len(tickets)} tickets from {input_csv.name} -> {output_csv}")
    for n, ticket in enumerate(tickets, 1):
        key = ticket_key(ticket)
        if key in saved:
            row, note = saved[key], "(saved earlier)"
        else:
            try:
                row, _ = triage(ticket)
                saved[key] = row                       # only real results are saved, not errors
                progress_file.parent.mkdir(parents=True, exist_ok=True)
                progress_file.write_text(json.dumps(saved, ensure_ascii=False, indent=1), encoding="utf-8")
                note = ""
            except Exception as error:                 # D45
                row, note = error_row(ticket, error), f"ERROR: {str(error)[:80]}"
        rows.append(row)
        write_csv(rows, output_csv)                    # D44: progress is on disk after every ticket
        first_line = ticket["issue"].splitlines()[0][:50] if ticket["issue"] else ""
        print(f"[{n:>2}/{len(tickets)}] {row['status']:9} {row['request_type']:15} "
              f"{row['product_area'] or '-':24} {first_line} {note}")

    problems = validate(rows)
    replied = sum(r["status"] == "replied" for r in rows)
    print(f"\nDone in {time.time() - start:.0f}s: {replied} replied, {len(rows) - replied} escalated.")
    print("Self-check: OK" if not problems else "Self-check problems:\n  " + "\n  ".join(problems))
    return rows


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Support triage agent for HackerRank, Claude and Visa tickets.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="ticket CSV (Issue, Subject, Company)")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="where to write the results")
    parser.add_argument("--limit", type=int, help="only handle the first N tickets")
    parser.add_argument("--fresh", action="store_true", help="ignore saved progress and redo every ticket")
    args = parser.parse_args(argv)
    rows = run(args.input, args.output, limit=args.limit, fresh=args.fresh)
    return 0 if not validate(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
