r"""
reader.py: Step 1 (READ).

Job: load tickets from a CSV file and clean them up, so every later step
gets tidy, predictable input.

Each ticket comes out as a small dictionary with exactly 3 fields:
    {"issue": "...", "subject": "...", "company": "HackerRank" | "Claude" | "Visa" | "None"}
"""

import csv
from pathlib import Path

KNOWN_COMPANIES = {"HackerRank", "Claude", "Visa"}


def clean_company(raw: str) -> str:
    """D1: trim spaces; anything that isn't one of our 3 companies becomes "None"."""
    value = (raw or "").strip()
    return value if value in KNOWN_COMPANIES else "None"


def load_tickets(csv_path: str | Path) -> list[dict]:
    """Read a ticket CSV and return a list of clean tickets."""
    tickets = []
    with open(csv_path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            # The input files use capitalised headers ("Issue"); make them
            # lowercase so the rest of the code doesn't care about the style.
            row = {key.strip().lower(): value for key, value in row.items()}

            tickets.append({
                # D3: keep line breaks inside the message, only trim the ends.
                "issue": (row.get("issue") or "").strip(),
                # D2: a blank subject stays as empty text.
                "subject": (row.get("subject") or "").strip(),
                "company": clean_company(row.get("company")),
            })
    return tickets


# Lets you try it directly:  .venv\Scripts\python.exe code\reader.py
if __name__ == "__main__":
    project = Path(__file__).resolve().parent.parent
    for t in load_tickets(project / "support_tickets" / "support_tickets.csv")[:3]:
        print(t)
