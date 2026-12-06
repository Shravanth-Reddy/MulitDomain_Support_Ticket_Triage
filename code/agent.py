r"""
agent.py: joins the six steps into one function, `triage(ticket)`.

    1 READ        reader.py      (done before this function is called)
    2 UNDERSTAND  understand.py  Gemini fills the ticket form
    3 SAFETY      safety.py      code: escalate / refuse / out of scope / continue
    4 LOOK UP     lookup.py      keyword + meaning search over the help articles
    5 DECIDE      decide.py      Gemini judges coverage, code decides reply vs escalate
    6 WRITE       write.py       response, product_area, justification

Returns (row, trace): `row` has the 8 output columns; `trace` keeps the
intermediate results so we can explain or debug any decision.
"""

from decide import decide
from lookup import build_meaning_queries, build_queries, search
from safety import check_safety
from understand import understand
from write import (ESCALATED_REPLY, REFUSE_REPLY, build_justification, folder_area,
                   write_answer, write_off_topic)


def _row(ticket, response, product_area, status, request_type, justification):
    return {
        "issue": ticket["issue"],
        "subject": ticket["subject"],
        "company": ticket["company"],
        "response": response,
        "product_area": product_area,
        "status": status,
        "request_type": request_type,
        "justification": justification,
    }


def triage(ticket: dict) -> tuple[dict, dict]:
    u = understand(ticket)                                        # Step 2
    safety = check_safety(u)                                      # Step 3
    all_risks = [r for r in u.risk_signals if r != "none"]
    trace = {"understanding": u, "safety": safety, "sources": []}

    if safety.path == "escalate":
        j = build_justification("escalated", safety.reason, u.request_type, all_risks)
        return _row(ticket, ESCALATED_REPLY, "", "escalated", u.request_type, j), trace

    if safety.path == "refuse":
        j = build_justification("replied", safety.reason, "invalid", all_risks)
        return _row(ticket, REFUSE_REPLY, "", "replied", "invalid", j), trace

    if safety.path == "out_of_scope":
        j = build_justification("replied", safety.reason, "invalid", all_risks)
        return _row(ticket, write_off_topic(ticket), "", "replied", "invalid", j), trace

    # safety.path == "continue"
    hits = search(build_queries(ticket, u), company=u.company,     # Step 4
                  meaning_queries=build_meaning_queries(ticket, u))
    d = decide(ticket, u, hits, safety.carried_risks)             # Step 5
    trace.update(decision=d, sources=d.sources)
    area_hint = folder_area(d.sources[0].path) if d.sources else ""

    if d.status == "escalated":
        j = build_justification("escalated", d.reason, u.request_type, all_risks, d.sources, d.judgement)
        return _row(ticket, ESCALATED_REPLY, area_hint, "escalated", u.request_type, j), trace

    company = u.company if u.company != "None" else d.sources[0].company
    reply, problems = write_answer(ticket, d.sources, d.judgement, company)   # Step 6
    if problems:
        # D29: the reply still contained details not found in the sources -> do not send it.
        reason = "Draft reply contained details not found in the help articles (" + "; ".join(problems) + ")."
        j = build_justification("escalated", reason, u.request_type, all_risks, d.sources, d.judgement)
        return _row(ticket, ESCALATED_REPLY, reply.product_area, "escalated", u.request_type, j), trace

    j = build_justification("replied", d.reason, u.request_type, all_risks, d.sources, d.judgement)
    return _row(ticket, reply.response, reply.product_area, "replied", u.request_type, j), trace


if __name__ == "__main__":
    demo = {"issue": "Where can I report a lost or stolen Visa card from India?", "subject": "Card stolen",
            "company": "Visa"}
    row, _ = triage(demo)
    for k, v in row.items():
        print(f"{k:14}: {v}")
