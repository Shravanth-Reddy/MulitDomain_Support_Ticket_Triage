r"""
test_safety.py: checks Step 3 (SAFETY) against tests written BEFORE coding.
Pure code: no Gemini calls, free to run.

Run it with:  .venv\Scripts\python.exe code\test_safety.py
"""

from safety import check_safety
from understand import Understanding


def form(request_type, risks):
    """Build a pre-filled Step 2 form, as if Gemini had returned it."""
    return Understanding(company="None", request_type=request_type, requests=["x"],
                         search_query="", risk_signals=risks)


passed = 0
cases = [
    # name, form, expected path, expected carried risks (None = don't check)
    ("S1 outage -> escalate",                    form("bug", ["outage"]),                            "escalate", None),
    ("S2 off-topic -> out_of_scope",             form("invalid", ["none"]),                          "out_of_scope", None),
    ("S3 only a trick -> refuse",                form("invalid", ["prompt_injection"]),              "refuse", None),
    ("S4 real problem + trick -> continue",      form("product_issue", ["prompt_injection"]),        "continue", []),
    ("S5 fraud -> continue, carry warning sign", form("product_issue", ["fraud_or_security"]),       "continue", ["fraud_or_security"]),
    ("S6 normal question -> continue",           form("product_issue", ["none"]),                    "continue", []),
    ("S7 invalid + outage -> escalate wins",     form("invalid", ["outage"]),                        "escalate", None),
]

for name, f, want_path, want_risks in cases:
    got = check_safety(f)
    ok = got.path == want_path and (want_risks is None or got.carried_risks == want_risks)
    passed += ok
    print("PASS" if ok else "FAIL", name, f"(got {got.path}, carried {got.carried_risks})")

print(f"\n{passed} of {len(cases)} tests passed")
