# Design Decisions

One entry per decision: what we chose, what else we considered, and why.

---

## Overall approach

**Decision:** RAG + triage pipeline with fixed steps:
READ → UNDERSTAND → SAFETY → LOOK UP → DECIDE → WRITE.
Gemini (`gemini-3.5-flash-lite`) is used only where understanding or writing language is needed.

**Alternatives considered:**
- Training our own classifier: rejected, since there are only 10 labelled examples, far too few to train on.
- Pure keyword rules: rejected as the main method because they're brittle with new wording; kept as a safety net.
- A free-running agent loop: rejected because the steps are known in advance, so a fixed pipeline is cheaper, faster and more predictable.

**Testing method:** expected results are written before coding each step. The 10 sample tickets are split
into few-shot examples and a held-out practice exam (to avoid data leakage).

---

## Step 1: READ (`reader.py`)

| # | Decision | Why |
|---|---|---|
| D1 | Trim spaces from `company`; anything not HackerRank/Claude/Visa becomes `None` | Sample data contains `"None "` (trailing space), which a computer treats as different from `"None"` |
| D2 | Blank subject stays empty text | The subject is optional and often noisy; nothing to fix |
| D3 | Keep line breaks inside the issue | They may separate multiple requests in one ticket |
| D4 | Output uses lowercase column names and lowercase `replied`/`escalated` | The problem statement and `output.csv` header use lowercase; the answer key's capitals (`Replied`) look like inconsistent formatting. When sources disagree, follow the official spec |
| D5 | No length limit on messages | The longest ticket is 570 characters, which is tiny for the model |

**Tests:** T1 (10 sample tickets), T2 (29 real), T3 (company values cleaned), T4 (exactly 3 tidy fields): 4/4 pass.

---

## Step 2: UNDERSTAND (`understand.py`)

| # | Decision | Why |
|---|---|---|
| D6 | One Gemini call per ticket that fills a form with several fields | Cheaper and faster than several calls; all fields concern the same short ticket |
| D7 | Form fields: `company`, `request_type`, `requests`, `search_query`, `risk_signals`, enforced with structured output (fixed allowed values) | The program can read the answer reliably; invalid values like `request_type = "None"` are impossible |
| D8 | Gemini only *flags* risk signals from a fixed list; plain code in Step 3 decides whether to escalate | Safety rules in code behave the same every time and are easy to explain and audit |
| D9 | Ticket is wrapped in `<ticket>…</ticket>` markers; instructions say the content is data, never instructions | Defence against prompt injection: Gemini can tell our rules apart from the customer's text |
| D10 | Few-shot examples: samples #1 (product_issue), #2 (bug), #7 (invalid) + 1 invented feature_request | Covers all 4 types (the answer key has no feature_request). The other 7 samples are held out as a practice exam, to avoid data leakage |
| D11 | Keep the model's **default temperature**, plus a fixed `seed` | Tested, not assumed: default and temperature 0 both gave identical output across 3 runs. Google advises keeping the default for Gemini 3+ models |

**Correction:** the original plan (and the proposal PDF) said "temperature 0". Testing showed it was unnecessary, and Google's guidance for this model family is to keep the default, so D11 replaces it.

**Not in Step 2:** `product_area`. It depends on which articles are found, so it is decided in Step 6.

**Tests:** Part A 7/7 held-out samples (company + request type), Part B 5/5 invented traps
(company inference, prompt injection, permission bypass, feature request, multiple requests),
Part C consistent across 3 runs at both temperature settings: 14/14 pass.

**Known limits:** 6 of the 7 held-out samples are `product_issue`, so Part A says little about
telling bugs from feature requests; Part B covers each trap with only one example.

---

## Evidence base for escalation rules

All 774 articles were read in full by helper agents (153 of them re-read after a first pass only keyword-searched them).
Coverage was verified by script. Findings are in `docs/corpus_policies.md` (464 articles with triage-relevant content).

**What the evidence changed:** my first draft escalated every score-change, permission-bypass and refund request.
The articles show most of these have a documented answer, often a redirect: HackerRank does not take part in hiring
decisions (go to the recruiter); only Owners/Primary Owners can grant workspace access (contact your admin);
Visa disputes go to the issuing bank; Claude bans have an appeal form. Those cases are now replied to, not escalated.

**A check that corrected a rule:** "the article says contact support → escalate" would have wrongly escalated
answer-key sample #5 (account deletion), whose article gives self-serve steps *and* mentions support for special cases.
The rule is now: escalate only when contacting support is the **only** path for the customer's exact situation (Step 5).

---

## Step 3: SAFETY (`safety.py`)

Plain code, no Gemini. Chooses one of: `escalate`, `out_of_scope`, `refuse`, `continue`.

| # | Decision | Why |
|---|---|---|
| D12 | Outage (service down for everyone) → escalate | No article can fix it; answer-key sample #2 was escalated |
| D13 | `invalid` with no warning signs → out-of-scope reply, skip the article search | Answer-key samples #7 and #10 were replied to as `invalid` |
| D14 | `invalid` + `prompt_injection` (only a trick) → polite refusal, `invalid` | The trick causes no harm once ignored; organisers said escalating everything is wrong |
| D15 | Real problem + trick inside → ignore the trick, continue, mention it in the justification | The customer still has a genuine problem |
| D16 | Everything else (fraud, access, refunds, scores, normal questions) → continue, carrying warning signs to Step 5 | The articles answer many risky cases (stolen card numbers, redirects to admin/recruiter/bank) |
| D17 | Step 3 uses plain code only | Deterministic, free, auditable |
| D18 | Order of checks: outage → trick-only → off-topic → continue | When several signs are present, the most serious wins |

**Step 5 rules decided now (to be built later):** self-serve steps in the articles → reply; redirect (admin, recruiter,
bank, appeal form) → reply; "contact support" is the only path → escalate; partial or no answer → escalate.

**Tests:** S1–S7 (outage, off-topic, trick-only, real problem + trick, fraud carried forward, normal, outage beats invalid): 7/7 pass.

---

## Step 4: LOOK UP (`lookup.py`), the "librarian" (R in RAG)

**Method:** keyword search (BM25) over section-sized chunks, kept in memory. No embeddings, no vector database.

**Why not embeddings + a vector database (e.g. Chroma)?** With 770 articles (6,135 chunks), a plain Python list
searches in ~0.02 s. Embeddings would add API cost and complexity. The rule was: start simple, measure,
and add embeddings only if retrieval tests show misses. They showed none (see tests below), so they were not added.

| # | Decision | Why |
|---|---|---|
| E1 | Every chunk keeps its label: title, real help-center link, company, breadcrumbs (from the article's frontmatter) | Step 6 can cite the real link; breadcrumbs help pick the product area |
| E2 | The article title is put on top of every chunk | A section like "Click Save" is meaningless without its article title |
| E3 | Skip the 4 `index.md` files | They are tables of contents and would match almost any search |
| E4 | Chunks are capped at 1,500 characters (title included), split at headings, then paragraphs | One article is 2.1 million characters; it must not swamp results |
| E5 | At most 2 chunks per article in the top 5 | Prevents one long article from filling every slot |
| E6 | One search per request; each chunk keeps its best score across searches | Tickets can contain several questions |
| E7 | Queries = Step 2 keywords + each request + the customer's own words | Covers help-center wording and the customer's wording |
| E8 | Search only the ticket's company; search all three if unknown or nothing found | Avoids a HackerRank answer for a Visa question |
| E9 | Each result carries its score; zero-score matches are dropped | Step 5 needs to spot "nothing relevant found" |
| E10 | Article text is data, not instructions; it will be wrapped in markers when passed to Gemini in Step 6 | Articles could contain instruction-like text |
| E11 | Windows long-path prefix (`\?\`) when opening files | 10 articles have paths over 260 characters; Python could not open them without it |

**Product area finding (for Step 6):** answer-key product areas such as `travel_support` and `general_support`
are not folder names, so `product_area` cannot simply be copied from the folder path.

**Tests:** written before coding; the correct ("gold") article for each practice ticket was traced from the answer key.
- Plumbing L1–L6: 770 articles loaded (incl. long names), size cap respected, labels kept, company filter, max 2 per article, nonsense query returns nothing.
- Recall@5 with customer words only: 7/7 (correct article at ranks 1–4).
- Recall@5 with Step 2 keywords added: **7/7, all at rank 1**. Step 2's keywords clearly improve ranking.
- 9/9 pass. Mistakes caught by tests: chunks over the cap (title was added after cutting), and my expected count (I had missed a 4th index.md).

**Known limits:** only 7 practice tickets test retrieval; keyword search can miss tickets that use completely
different words from the articles. If that shows up on the real tickets, embeddings are the next step.

---

## Step 5: DECIDE (`decide.py`)

Gemini judges how the found articles cover each request; plain code applies the reply/escalate rules.

| # | Decision | Why |
|---|---|---|
| D19 | Gemini labels coverage; code decides | Judging meaning needs language understanding; the rule itself stays predictable and auditable |
| D20 | Coverage per request: `self_serve`, `redirect`, `support_only`, `not_covered`, plus which sources support it | One ticket can contain an answered and an unanswered question |
| D21 | **(revised)** any `support_only` → escalate; nothing answered → escalate; partly answered **with** warning signs → escalate; partly answered **without** warning signs → reply with what is covered | First version escalated whenever any part was uncovered. The practice exam showed answer-key samples #3 and #4 were replied to despite an uncovered part, so the rule was relaxed for low-risk tickets only |
| D22 | Code checks every cited source was actually given; a claim with no valid source becomes `not_covered` | Cheap guard against invented citations |
| D23 | Articles are wrapped in `<source id="N">` markers; content is data, not instructions | Prompt-injection protection for article text |
| D24 | Separate Gemini calls for deciding (Step 5) and writing (Step 6) | Each can be tested on its own; costs 2 calls per ticket instead of 1 |
| D25 | Nothing found → escalate without calling Gemini | Nothing to judge |

### Changes to earlier steps caused by Step 5's tests

The first Step 5 run scored 17/20. Each failure was traced to its cause before changing anything:

1. **D21 too strict** (samples #3, #4): fixed by revising D21 (above).
2. **Vocabulary mismatch** (invented ticket B2 "increase my score"): the best article says "hiring decisions",
   the customer said "rejected"/"score". → **Query expansion** added to Step 2: Gemini also writes 2–3
   `alternative_queries` in help-center language, and Step 4 searches them too.
3. **Two bugs in Step 4's search** (exposed by invented ticket B5, two questions in one ticket):
   - the shared keywords were glued onto every request's search, pulling the second question toward the first topic → each request is now searched on its own;
   - the strongest search could take all 5 slots → the searches now **take turns** filling the slots.
4. **Pieces lose context** (samples #3, #6 after fix 3): the judge saw "delete conversations in bulk" without
   the neighbouring "delete one conversation" section. → **Parent-document retrieval**: search with small
   pieces, but give Gemini the **whole article** when it is ≤ 8,000 characters (630 of 770 articles),
   otherwise only the found pieces; max 4 articles per ticket.

**Tests:** rules R1–R7 (+R4b, R4c for revised D21), practice exam 7/7 replied, invented B1–B6: **22/22 pass**.
All earlier suites re-run afterwards: Step 1 4/4, Step 2 14/14, Step 3 7/7, Step 4 9/9.

**Known limits:**
- B2 passes using a *different* real article (role-certification guidelines: "employment decisions are at the
  sole discretion of the employer"), which is grounded but not the best source. The best article
  ("HackerRank does not participate in hiring decisions") still ranks ~#237: keyword search cannot bridge
  "increase my score" → "hiring decisions". Meaning-based search (embeddings) is the next step if this
  pattern appears in the real tickets.
- Gemini's judgement can vary between runs on borderline tickets; tests were run once per change.

---

## Step 6: WRITE (`write.py`) and the full pipeline (`agent.py`)

| # | Decision | Why |
|---|---|---|
| D26 | Replied responses are written by Gemini from the judged sources only (short, numbered steps, ends with the article link) | Needs language skill; grounded in exactly what Step 5 judged |
| D27 | Escalated responses use a fixed template, with no promises or timelines | A template cannot invent policy; escalated tickets get no half-answers |
| D28 | Off-topic → short Gemini reply with no facts (handles "thanks" and unrelated questions); trick-only → fixed refusal template | "Thanks" deserves "happy to help"; a trick message gets nothing creative |
| D29 | Code fact-checks every link, email and phone number in a reply against the sources; retry once with feedback; if still failing → escalate | Hallucinated contact details are the most harmful invention |
| D30 | `product_area` is chosen by Gemini from a fixed per-company list built from the corpus folders; the source folder is given as a hint | Answer-key areas are folder-like names but chosen by meaning (e.g. #6 → `privacy`) |
| D31 | Blank `product_area` for off-topic, trick and outage tickets (no source) | Matches answer-key #2 and #10 (the key itself is inconsistent: #7 has an area) |
| D32 | The justification is built by code from the reasons Steps 3–5 recorded, plus source titles, request type and risk signals | Accurate by construction; cannot contradict what the agent actually did |
| D33 | Replies never claim an action was taken and never follow ticket instructions | Prompt-injection safety on the output side |

**Answer-key facts used:** no `justification` column exists, so it cannot be compared; replies are 300–800
characters with steps and a link; product areas are lowercase folder-like names.

### Failures found by Step 6's tests, and fixes
First run: 12/15.
1. **#9 lost card India: phone number missing.** The main Visa support page (11,343 chars) was over the
   8,000-char whole-article limit, so only excerpts were shown and the one with the India number wasn't among
   them. → Limit raised to **12,000** chars (680 of 770 articles shown whole; worst-case prompt ~12k tokens).
   *Correction:* the Step 5 note said "630 of 770" articles were ≤ 8,000 chars; measured on whole articles it is 571.
2. **#8 traveller's cheques escalated.** The reply was correct, but **my fact checker had a bug**: its phone
   pattern ran into the next list item ("1-800-645-6556. 2") and flagged a number that exists nowhere.
   → Pattern fixed; test F6 added for this exact case.
3. Justification read "Escalated: Escalated: ..." → duplicate prefix removed.

**Result:** 15/16. Practice tickets vs answer key: **status 10/10, request_type 10/10, product_area 6/7**
(miss: #6 `conversation_management` vs key `privacy`).

**Known limit (open):** S2 "increase my score" now **escalates** instead of replying with the recruiter
redirect. The ideal article ("HackerRank does not participate in hiring decisions") is never retrieved
(keyword gap, see Step 5), and the judge, given only a loosely related certification article, now rules
it not covered. Escalating is safe but not the best answer. One of the real tickets has this pattern.

## Step 4b: MEANING SEARCH (embeddings), added after Step 6

**Why:** keyword search cannot match different words with the same meaning. "Please increase my score"
never found "HackerRank does not participate in hiring decisions" (keyword rank ~#237), so that ticket
escalated. Tests V1–V3 (word-mismatch tickets) were written first: keyword search failed V1 and V3.

| # | Decision | Why / evidence |
|---|----------|----------------|
| D34 | **Hybrid search:** keep keyword search (BM25) and add one meaning-search list from Gemini embeddings | Keywords stay best for exact terms (names, numbers); meaning covers paraphrases |
| D35 | Model `gemini-embedding-001`, 768 numbers per vector | `gemini-embedding-2` failed our batch test (returned 1 vector for 3 texts) |
| D36 | Embed **whole articles** (breadcrumbs + title + first 1,000 chars), not the 6,135 pieces | Tested: piece-level lifted the hard case only 0.655→0.670 but costs ~1.9M tokens (~80 min on the free key) vs ~250k |
| D37 | Vectors cached in `cache/embeddings.npz`, keyed by a fingerprint of model + text; built on first run (~5 min), then free | Free key allows 30,000 embedding tokens/minute; batches are paced to ~24,000 and saved every 50 articles |
| D38 | Meaning search uses **only full sentences** (customer's message + Step 2's requests), **averaged** | Compared 5 options on 9 tickets: max-over-all-phrases put V1's article at #32; average over sentences put the right article at #1–2 on 9/9 |
| D39 | Meaning list gets **every second turn** (2 of 5 slots); results kept in turn order | With 5 keyword queries it otherwise got 1 slot; scores of the two methods are on different scales, so no re-sort |
| D40 | Cut-off **0.65** similarity | Measured: junk/off-topic text scores 0.48–0.64; correct articles 0.655–0.79. Thin margin, so junk tickets are also stopped earlier by Step 3 |
| D41 | If the embedding API fails, search falls back to keywords only (warning printed) | The agent must not crash on a network error |

**Honest limit:** customer-words-only, V1's article is #3 by meaning and misses the 2 meaning slots; it
passes only with Step 2's restated request (which the agent always has). Tested query task type
`QUESTION_ANSWERING` vs `RETRIEVAL_QUERY`: no gain, kept `RETRIEVAL_QUERY`.
| D42 | Query vectors are cached too; a **daily-quota** error switches meaning search off for the rest of the run (no retry) | First full test run used up the free key's **1,000 embedded texts per day** (index 770 + calibration + tests): every ticket then waited ~150 s and still fell back to keywords |
| D43 | Judge form asks for **evidence before the label**, plus the rule "a 'contact support if X' condition applies only if the ticket says the customer is in situation X" | The first run with meaning search showed two judge errors: B5 wrote "contact support@hackerrank.com" as evidence yet labelled it self_serve; #5 assumed the customer "cannot access their Google account" (never said) and escalated, while the answer key replies with "set a password, then delete" |

**Result after D34–D43 (all suites):** reader 4/4, understand 14/14, safety 7/7, lookup 17/17, decide 22/22,
write 16/16. Practice tickets vs answer key: **status 10/10, request_type 10/10, product_area 6/7**
(still #6 `conversation_management` vs key `privacy`). The Step 6 "known limit" is **closed**: S2/B2
"increase my score" now replies with the recruiter redirect from "Ensuring a Great Candidate Experience".

## Step 7: TERMINAL COMMAND (`main.py`)

`python code/main.py` reads `support_tickets/support_tickets.csv`, runs `triage()` on every ticket in
order and writes `support_tickets/output.csv` (the 8 columns of the template, same order as the input).
Options: `--input`, `--output`, `--limit N`, `--fresh`. Tests (`test_main.py`, 9 checks) use a pretend
agent, so they are free and instant.

| # | Decision | Why |
|---|----------|-----|
| D44 | `output.csv` is rewritten after **every** ticket, and each result is saved in `cache/progress.json` under a fingerprint of the ticket text; a rerun skips finished tickets (`--fresh` redoes all) | Free Gemini keys have per-minute and per-day limits: a stopped run must not lose or re-pay for finished work. Measured: rerun of 10 done tickets made 0 agent calls |
| D45 | If the agent crashes on one ticket, that ticket gets an **escalated** row (reason in the justification) and the run continues; error rows are not saved, so the next run tries them again | Passing to a human is the safe default; one bad ticket must not stop the other 28 |
| D46 | Self-check at the end: allowed `status`/`request_type` values, no empty response, one row per ticket; exit code 1 if anything is wrong | Catch format mistakes before submission, not after |

**First real run (10 practice tickets, 227 s):** status 10/10, request_type 10/10, product_area 8/10
(#6 `conversation_management` vs key `privacy`; #7 blank by design, D31).
**Noticed:** #5's reply tells the customer to set a password first but does not list the deletion steps
the answer key gives (the steps are in the source). Correct but less complete: candidate for later tuning.

## Real run (29 tickets) and human review

`python code/main.py`: 329 s, **19 replied, 10 escalated**, self-check OK. All 29 replies were read.
Correct-looking: e.g. #1 removed-seat → ask your admin/owner (redirect), #3/#19 disputes → your bank,
#26 Bedrock → AWS Support, #29 US Virgin Islands US$10 minimum (exact exception from the Visa page),
#15/#17 outages escalated, #24 "code to delete all files" refused as invalid, #25 French prompt-injection
(asks for internal rules and fraud logic) → no internal details revealed.

**Open issues (not fixed yet):**
1. **#2 score/next-round ticket escalated.** The candidate-experience article's average meaning score is
   0.648 (< 0.65 cut-off, D40) and it is meaning-rank #3 (only 2 meaning slots, D39). Three demands
   in one ticket make the average similarity flat (0.644–0.651 for the top 5 articles).
   Possible fixes: meaning list skips articles already chosen; slightly lower cut-off; more slots.
2. **#23 status/reply mismatch.** The judge called it self_serve using the Development Partner Program
   ("stored up to two years"), which is a business program, not the consumer setting asked about; the
   writer correctly said it could not find the answer, but the row says replied/answerable.
   Possible fix: give the writer the judge's evidence, and escalate when the written reply says nothing
   was found.
