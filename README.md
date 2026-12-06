# Multi-Domain Support Ticket Triage Agent

A terminal-based AI agent that reads customer support tickets for three companies
(**HackerRank**, **Claude** and **Visa**) and, for each ticket, decides:

| Output | Meaning |
|---|---|
| `status` | `replied` (the agent answers) or `escalated` (passed to a human) |
| `request_type` | `product_issue`, `feature_request`, `bug` or `invalid` |
| `product_area` | the support category the ticket belongs to |
| `response` | the reply to the customer, written **only** from the official help articles |
| `justification` | a short explanation of why the agent decided this |

The agent uses **only** the 774 help-center articles in `data/`, with no outside knowledge. It
escalates risky or unsupported tickets instead of guessing, and it ignores instructions hidden
inside tickets (prompt injection).

Built for the HackerRank Orchestrate (May 2026) challenge. The original task is in
[`problem_statement.md`](problem_statement.md) and [`docs/challenge_README.md`](docs/challenge_README.md).

---

## How it works

The agent is a fixed **pipeline** of 6 steps. Gemini does the reading and writing, but the safety
and decision **rules are plain Python code**. The model notices things; the code decides.

```
ticket ─► 1 READ ─► 2 UNDERSTAND ─► 3 SAFETY ─► 4 LOOK UP ─► 5 DECIDE ─► 6 WRITE ─► output row
          reader     understand      safety      lookup       decide      write
```

| Step | File | What it does |
|---|---|---|
| 1 READ | `reader.py` | Loads the CSV and cleans each ticket (company names, spaces) |
| 2 UNDERSTAND | `understand.py` | Gemini fills a fixed form: company, request type, the separate requests, search phrases and risk signals. It learns from 4 worked examples (few-shot) |
| 3 SAFETY | `safety.py` | Code rules: outages escalate, trick messages are refused, off-topic messages get a polite short reply |
| 4 LOOK UP | `lookup.py` | Finds the most relevant articles with **hybrid search**: keyword search (BM25) over 6,135 article sections, plus meaning search (Gemini embeddings) over 770 articles |
| 5 DECIDE | `decide.py` | Gemini judges, for each request, whether the articles answer it; code rules turn that into `replied` or `escalated` |
| 6 WRITE | `write.py` | Gemini writes the reply from the articles only. Code then **fact-checks** every link, email and phone number against the articles, and builds the justification |

`agent.py` joins the steps; `main.py` is the terminal command that runs them on a whole CSV file.
Every design choice, with the evidence behind it, is logged in
[`code/DECISIONS.md`](code/DECISIONS.md) (D1–D46).

**Safety features**
- Ticket and article text is wrapped in markers and treated as data, never as instructions.
- Replies may only contain links, emails and phone numbers that appear in the source articles.
  If a reply still has one after a retry, the ticket is escalated.
- Replies never claim that an action was taken ("I have refunded…").
- If the agent crashes on a ticket, that ticket is escalated and the run continues.

**Results on the 10 practice tickets** (held out from the examples the model learns from):
status 10/10, request_type 10/10, product_area 8/10. Automated tests: 89 checks, all passing.

---

## Setup: step by step

You need **Python 3.10 or newer** (developed with 3.13), **git**, and a free **Gemini API key**.

### Step 1: Get the code

**Windows only, do this first:** 10 help articles have very long file names, and Windows git
refuses them unless long paths are switched on:
```powershell
git config --global core.longpaths true
```

Then:
```bash
git clone https://github.com/Shravanth-Reddy/MulitDomain_Support_Ticket_Triage.git
cd MulitDomain_Support_Ticket_Triage
```

### Step 2: Create a virtual environment (a private toolbox for this project)

Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

> If PowerShell says running scripts is disabled, run
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or skip activating and use
> `.venv\Scripts\python.exe` in place of `python` in the commands below.

### Step 3: Install the libraries

```bash
pip install -r code/requirements.txt
```

### Step 4: Add your Gemini API key

1. Get a free key at <https://aistudio.google.com/apikey>.
2. Copy the example settings file and name the copy `.env`:
   - Windows: `copy .env.example .env`
   - macOS / Linux: `cp .env.example .env`
3. Open `.env` and replace `paste-your-key-here` with your key.

`.env` is listed in `.gitignore`, so the key is never uploaded. The code reads it only from there
(or from the `GEMINI_API_KEY` environment variable).

### Step 5: Check the connection (optional)

```bash
python code/hello_gemini.py
```

### Step 6: Run the agent

```bash
python code/main.py
```

This reads `support_tickets/support_tickets.csv` and writes `support_tickets/output.csv`.
Each ticket is printed as it is handled:

```
Triage 29 tickets from support_tickets.csv -> ...\support_tickets\output.csv
[ 1/29] replied   product_issue   team_and_enterprise_plans I lost access to my Claude team workspace after ou
[ 2/29] escalated product_issue   settings                 I completed a HackerRank test, but the recruiter r
...
[29/29] replied   product_issue   general_support          i am in US Virgin Islands and the merchant is sayi

Done in 329s: 19 replied, 10 escalated.
Self-check: OK
```
(That is the real run whose results are in `support_tickets/output.csv`.)

Useful options:

| Command | What it does |
|---|---|
| `python code/main.py --limit 3` | only the first 3 tickets (a quick try) |
| `python code/main.py --input support_tickets/sample_support_tickets.csv --output sample_output.csv` | run on the 10 practice tickets |
| `python code/main.py --fresh` | ignore saved progress and redo every ticket |

---

## Good to know

- **Time:** about 5–15 minutes for 29 tickets on a free key (5.5 minutes in our run). Free keys allow only a few calls
  per minute, so the agent waits and retries automatically when it hits the limit.
- **Stopped run?** Just run the same command again. Results are saved after every ticket
  (`cache/progress.json`), and finished tickets are skipped.
- **Meaning-search index:** `cache/embeddings.npz` (the 770 article vectors) is included, so
  you don't spend your key's daily embedding allowance (1,000 texts/day on a free key) rebuilding it.
  If it is deleted, it is rebuilt automatically on the first run (about 5 minutes).
- **If embeddings are unavailable** (daily limit reached, network trouble), search falls back to
  keywords only and the run still finishes.
- **Model:** `gemini-3.5-flash-lite` by default; change `GEMINI_MODEL` in `.env` to use another.
- **Repeatable:** a fixed seed (42) is used for every Gemini call.

---

## Running the tests

From the project folder (each file prints `N of N tests passed`):

```bash
python code/test_reader.py      # 4 checks, no API calls
python code/test_safety.py      # 7 checks, no API calls
python code/test_main.py        # 9 checks, uses a pretend agent, no API calls
python code/test_lookup.py      # 17 checks, a few API calls
python code/test_understand.py  # 14 checks
python code/test_decide.py      # 22 checks
python code/test_write.py       # 16 checks, runs the whole agent on the 10 practice tickets
```

---

## Project layout

```
.
├── README.md                    you are here
├── .env.example                 settings template (copy to .env and add your key)
├── code/
│   ├── main.py                  terminal command (entry point)
│   ├── agent.py                 joins the 6 steps
│   ├── reader.py  understand.py  safety.py  lookup.py  decide.py  write.py   the 6 steps
│   ├── llm.py                   shared Gemini access (retries, embeddings)
│   ├── test_*.py                automated tests
│   ├── DECISIONS.md             every design decision and the evidence for it
│   └── requirements.txt
├── data/                        774 help-center articles (HackerRank, Claude, Visa)
├── support_tickets/
│   ├── sample_support_tickets.csv   10 practice tickets with answers
│   ├── support_tickets.csv          29 tickets to triage
│   └── output.csv                   the agent's results
├── cache/embeddings.npz         saved meaning-search index
└── docs/                        project proposal, corpus notes, original challenge README
```

## Known limits

Found by reading all 29 replies of the real run:
- **Ticket #2** ("the recruiter rejected me … increase my score … move me to the next round") is
  escalated. The best article ("HackerRank does not participate in hiring decisions") scores 0.648
  by meaning, just under the 0.65 cut-off, and ranks #3, while meaning search gets 2 slots. Escalating
  is safe, but a reply pointing the candidate to the hiring company would be better.
- **Ticket #23** (how long is my data used for model training?) says it could not find the answer,
  which is honest: the only related article is about a business program. But it is marked
  `replied` with a justification saying it was answerable, so the status and the reply don't agree.
- One practice ticket's product area differs from the answer key (`conversation_management`
  vs `privacy`), and replies are sometimes shorter than the answer key's (they may skip steps).
- Product areas are chosen from a fixed list built from the corpus folders.
- The meaning-search cut-off (0.65) was measured on a small set of examples; junk text scores up
  to 0.64, so the margin is thin. Off-topic tickets are usually stopped earlier by the safety step.
