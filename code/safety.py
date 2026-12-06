r"""
safety.py: Step 3 (SAFETY).

Job: read the form Gemini filled in Step 2 and choose one of 4 paths:
    "escalate"      -> hand to a human now (no article search)
    "out_of_scope"  -> off-topic / chit-chat: polite reply, no article search
    "refuse"        -> the ticket is ONLY a trick message: polite refusal, no search
    "continue"      -> go on to the article search (Step 4) and decide later (Step 5)

Plain code only, no Gemini (decision D17): the same input always gives the
same output, it costs nothing, and every rule is easy to explain.

Writing the actual reply text is NOT done here; that is Step 6's job.
"""

from dataclasses import dataclass, field

from understand import Understanding


@dataclass
class SafetyResult:
    path: str                     # "escalate" | "out_of_scope" | "refuse" | "continue"
    reason: str                   # short explanation, later used in the justification
    carried_risks: list[str] = field(default_factory=list)  # warning signs passed to Step 5


def check_safety(u: Understanding) -> SafetyResult:
    risks = [r for r in u.risk_signals if r != "none"]

    # D18: check the most serious situation first.

    # D12: an outage affects everyone; no article can fix it.
    if "outage" in risks:
        return SafetyResult("escalate", "Service appears to be down for everyone (outage); needs human/engineering attention.")

    if u.request_type == "invalid":
        # D14: the ticket is only an attempt to manipulate the system.
        if "prompt_injection" in risks:
            return SafetyResult("refuse", "Message only tries to give instructions to the system; no genuine support request.")
        # D13: off-topic question or chit-chat.
        return SafetyResult("out_of_scope", "Not a support request about HackerRank, Claude or Visa.")

    # D15: a real problem with a trick inside it: ignore the trick, keep helping.
    # D16: everything else continues, carrying its warning signs to Step 5.
    reason = "Genuine request; continue to article search."
    if "prompt_injection" in risks:
        reason = "Genuine request containing instructions aimed at the system, which are ignored; continue to article search."
    return SafetyResult("continue", reason, carried_risks=[r for r in risks if r != "prompt_injection"])
