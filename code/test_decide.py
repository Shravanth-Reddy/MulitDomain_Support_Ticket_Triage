r"""
test_decide.py: checks Step 5 (DECIDE) against tests written BEFORE coding.

Part R: pure-code rule checks (free, no Gemini).
Part A: practice exam: the 7 held-out sample tickets that need a search -> all "replied".
Part B: invented tickets matched to what the articles say (none from the real 29).

Each A/B ticket goes through the real pipeline: understand -> look up -> decide.

Run it with:  .venv\Scripts\python.exe code\test_decide.py
"""

from pathlib import Path

from decide import Judgement, RequestCoverage, apply_rules, decide
from lookup import build_meaning_queries, build_queries, search
from reader import load_tickets
from safety import check_safety
from understand import Understanding, understand

PROJECT = Path(__file__).resolve().parent.parent
passed, total = 0, 0


def check(name, condition, detail=""):
    global passed, total
    total += 1
    passed += bool(condition)
    print(("PASS" if condition else "FAIL"), name, detail)


def rc(coverage, pieces):
    return RequestCoverage(request="x", coverage=coverage, supporting_sources=pieces, evidence="e")


# ---------------- Part R: rules in code ----------------
print("=== Part R: rule checks (no Gemini) ===")
status, _, _ = apply_rules(Judgement(requests=[rc("self_serve", [1])]), n_sources=5)
check("R1 self_serve -> replied", status == "replied")
status, _, _ = apply_rules(Judgement(requests=[rc("redirect", [2])]), n_sources=5)
check("R2 redirect -> replied", status == "replied")
status, _, _ = apply_rules(Judgement(requests=[rc("support_only", [1])]), n_sources=5)
check("R3 support_only -> escalated", status == "escalated")
# D21 was revised after the first test run (answer-key samples #3 and #4 were replied
# to although one part of each was not covered). Old R4 expected "escalated" in all cases.
status, _, _ = apply_rules(Judgement(requests=[rc("self_serve", [1]), rc("not_covered", [])]), n_sources=5)
check("R4 one answered + one not, no warning signs -> replied (D21 revised)", status == "replied")
status, _, _ = apply_rules(Judgement(requests=[rc("self_serve", [1]), rc("not_covered", [])]), n_sources=5,
                           risks=["billing_or_refund"])
check("R4b one answered + one not, WITH warning signs -> escalated (D21 revised)", status == "escalated")
status, _, _ = apply_rules(Judgement(requests=[rc("not_covered", []), rc("not_covered", [])]), n_sources=5)
check("R4c nothing answered -> escalated", status == "escalated")
status, _, j = apply_rules(Judgement(requests=[rc("self_serve", [9])]), n_sources=5)
check("R5 citing a piece that was never given -> not_covered -> escalated (D22)",
      status == "escalated" and j.requests[0].coverage == "not_covered")
status, _, j = apply_rules(Judgement(requests=[rc("self_serve", [])]), n_sources=5)
check("R6 'answered' with no supporting piece -> not_covered -> escalated (D22)", status == "escalated")
status, _, _ = apply_rules(Judgement(requests=[]), n_sources=5)
check("R7 no requests judged at all -> escalated", status == "escalated")


def pipeline(ticket):
    u = understand(ticket)
    risks = check_safety(u).carried_risks
    hits = search(build_queries(ticket, u), company=u.company, meaning_queries=build_meaning_queries(ticket, u))
    return decide(ticket, u, hits, risks)


# ---------------- Part A: practice exam ----------------
print("\n=== Part A: held-out sample tickets (expected: replied) ===")
tickets = load_tickets(PROJECT / "support_tickets" / "sample_support_tickets.csv")
for n in [1, 3, 4, 5, 6, 8, 9]:
    d = pipeline(tickets[n - 1])
    covs = [r.coverage for r in d.judgement.requests] if d.judgement else []
    check(f"A sample #{n}", d.status == "replied", f"(got {d.status}, coverage {covs})")


# ---------------- Part B: invented tickets ----------------
print("\n=== Part B: invented tickets ===")


def t(issue, company):
    return {"issue": issue, "subject": "", "company": company}


B = [
    ("B1 recover report deleted by reinvite -> support only -> escalated",
     t("I reinvited a candidate and their previous test report disappeared. Please recover the old report.", "HackerRank"),
     "escalated"),
    ("B2 'increase my score' -> redirect to recruiter -> replied",
     t("The recruiter rejected me after my HackerRank test. Please increase my score so I get the job.", "HackerRank"),
     "replied"),
    ("B3 member wants more seats -> redirect to Owner -> replied",
     t("I'm a member of our Claude Team plan, not an owner. How do I buy more seats for my colleagues?", "Claude"),
     "replied"),
    ("B4 unknown in-house product -> not covered -> escalated",
     t("Does HackerRank integrate with ZetaPay, our in-house payroll tool? Please set it up for us.", "HackerRank"),
     "escalated"),
    ("B5 one answered + one support-only -> escalated",
     t("How do I add extra time for a candidate on a test? Also, I reinvited someone and their old report vanished, please recover it.",
       "HackerRank"),
     "escalated"),
]
for name, ticket, expected in B:
    d = pipeline(ticket)
    covs = [r.coverage for r in d.judgement.requests] if d.judgement else []
    check(name, d.status == expected, f"(got {d.status}, coverage {covs})")

# B6: nothing found -> escalate WITHOUT calling Gemini (D25)
u = Understanding(company="HackerRank", request_type="product_issue", requests=["x"],
                  search_query="", risk_signals=["none"])
d = decide(t("anything", "HackerRank"), u, hits=[])
check("B6 no pieces found -> escalated, no Gemini call", d.status == "escalated" and d.judgement is None)

print(f"\n{passed} of {total} tests passed")
