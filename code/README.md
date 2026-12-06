# code/

The full project description and step-by-step setup are in the main [README](../README.md).

Quick run (from the project folder, after `pip install -r code/requirements.txt` and putting
`GEMINI_API_KEY` in `.env`):

```bash
python code/main.py                 # support_tickets/support_tickets.csv -> support_tickets/output.csv
python code/main.py --limit 3       # quick try on the first 3 tickets
```

Entry point: `main.py`. Pipeline: `reader.py` → `understand.py` → `safety.py` → `lookup.py` →
`decide.py` → `write.py`, joined in `agent.py`. Design decisions: [`DECISIONS.md`](DECISIONS.md).
