r"""
test_reader.py: checks Step 1 (READ) against the tests we wrote BEFORE coding.

Run it with:  .venv\Scripts\python.exe code\test_reader.py
"""

from pathlib import Path

from reader import load_tickets

PROJECT = Path(__file__).resolve().parent.parent
SAMPLE = PROJECT / "support_tickets" / "sample_support_tickets.csv"
REAL = PROJECT / "support_tickets" / "support_tickets.csv"

sample = load_tickets(SAMPLE)
real = load_tickets(REAL)


def check(name, condition, detail=""):
    print(("PASS" if condition else "FAIL"), name, detail)
    return condition


results = [
    # T1: the sample file has 10 tickets
    check("T1 sample has 10 tickets", len(sample) == 10, f"(got {len(sample)})"),

    # T2: the real file has 29 tickets
    check("T2 real has 29 tickets", len(real) == 29, f"(got {len(real)})"),

    # T3: no company value keeps stray spaces, and all are from the allowed list
    check(
        "T3 company values cleaned",
        {t["company"] for t in sample + real} <= {"HackerRank", "Claude", "Visa", "None"},
        f"(got {sorted({t['company'] for t in sample + real})})",
    ),

    # T4: every ticket has exactly issue/subject/company, with no spaces at the ends
    check(
        "T4 tidy fields",
        all(
            set(t) == {"issue", "subject", "company"}
            and all(v == v.strip() for v in t.values())
            for t in sample + real
        ),
    ),
]

print(f"\n{sum(results)} of {len(results)} tests passed")
