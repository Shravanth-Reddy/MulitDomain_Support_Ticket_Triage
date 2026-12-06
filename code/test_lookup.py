r"""
test_lookup.py: checks Step 4 (LOOK UP) against tests written BEFORE coding.

Part L: plumbing checks (free, no Gemini).
Part R: retrieval quality: for each practice ticket that needs a search, is the
        correct article in the top 5 results? ("recall@5")
        R-raw  uses only the customer's own words (free).
        R-full uses Step 2's keywords + requests + the customer's words (7 Gemini calls).

The correct ("gold") article for each ticket was found BEFORE writing lookup.py,
by tracing each answer-key reply back to its source article.

Run it with:  .venv\Scripts\python.exe code\test_lookup.py
"""

from pathlib import Path

from lookup import CHUNKS, MAX_CHUNK_CHARS, build_meaning_queries, build_queries, search
from reader import load_tickets

PROJECT = Path(__file__).resolve().parent.parent

passed, total = 0, 0


def check(name, condition, detail=""):
    global passed, total
    total += 1
    passed += bool(condition)
    print(("PASS" if condition else "FAIL"), name, detail)


# ---------------- Part L: plumbing ----------------
print("=== Part L: plumbing ===")
articles = {c.path for c in CHUNKS}
# 774 files minus 4 index.md tables of contents (claude, hackerrank, hackerrank_community, visa).
# The test first said "minus 3": I had missed hackerrank_community/index.md. Checked: it is a list of 42 links.
check("L1 all 770 real articles loaded (774 minus 4 index.md), incl. long file names",
      len(articles) == 770, f"(got {len(articles)})")
check("L2 no chunk bigger than the size cap",
      max(len(c.text) for c in CHUNKS) <= MAX_CHUNK_CHARS,
      f"(largest {max(len(c.text) for c in CHUNKS)} chars, cap {MAX_CHUNK_CHARS})")
check("L3 every chunk carries its label (title, company, path)",
      all(c.title and c.company in {"HackerRank", "Claude", "Visa"} and c.path for c in CHUNKS))
check("L3b chunks from articles with a link keep that link",
      sum(bool(c.url) for c in CHUNKS) / len(CHUNKS) > 0.95)

hits = search(["lost stolen card report"], company="Visa")
check("L4 company filter: Visa search returns only Visa articles",
      hits and all(h.chunk.company == "Visa" for h in hits))

hits = search(["test settings invite candidates"], company="HackerRank", k=5)
per_article = max(sum(h.chunk.path == p for h in hits) for p in {h.chunk.path for h in hits})
check("L5 at most 2 chunks per article in the results", per_article <= 2, f"(max {per_article})")

hits = search(["qwzx plmokn zzyzx"], company="None")
check("L6 nonsense query finds nothing", not hits, f"(got {len(hits)} results)")

# Added with embeddings (D34)
from lookup import ARTICLE_PATHS, article_vectors
vec = article_vectors()
check("L7 meaning index: one 768-number vector per article", vec.shape == (len(ARTICLE_PATHS), 768) == (770, 768),
      f"(got {vec.shape})")
hits = search(["lost stolen card report"], company="Visa", use_meaning=False)
check("L8 keyword-only fallback still works (used if the embedding API is down)",
      hits and all(h.chunk.company == "Visa" for h in hits))
from lookup import MIN_SIMILARITY, meaning_scores
for q in ["qwzx plmokn zzyzx", "Who played Iron Man in the movies?", "lorem ipsum dolor sit amet"]:
    top = max(meaning_scores([q]).values())
    check(f"L9 junk/off-topic '{q[:25]}' stays under the meaning cut-off", top < MIN_SIMILARITY,
          f"(best {top:.3f}, cut-off {MIN_SIMILARITY})")

# ---------------- Part R: retrieval quality ----------------
GOLD = {  # sample number -> acceptable correct articles
    1: ["data/hackerrank/screen/managing-tests/2979262079-modify-test-expiration-time.md"],
    3: ["data/hackerrank/screen/managing-tests/7530103378-test-variants.md"],
    4: ["data/hackerrank/screen/managing-tests/4811403281-adding-extra-time-for-candidates.md"],
    5: ["data/hackerrank/hackerrank_community/account-settings/manage-account/5618101592-delete-an-account.md",
        "data/hackerrank/hackerrank_community/account-settings/manage-account/1917106962-manage-account-faqs.md"],
    6: ["data/claude/claude/conversation-management/8230524-how-can-i-delete-or-rename-a-conversation.md"],
    8: ["data/visa/support/consumer/travelers-cheques.md",
        "data/visa/support/small-business/travelers-cheques.md"],
    9: ["data/visa/support.md"],
}
tickets = load_tickets(PROJECT / "support_tickets" / "sample_support_tickets.csv")


def run_recall(label, use_gemini):
    print(f"\n=== Part {label} ===")
    if use_gemini:
        from understand import understand
    found = 0
    for n, gold in GOLD.items():
        t = tickets[n - 1]
        u = understand(t) if use_gemini else None
        company = u.company if u else t["company"]
        hits = search(build_queries(t, u), company=company, k=5, meaning_queries=build_meaning_queries(t, u))
        ranks = [i + 1 for i, h in enumerate(hits) if h.chunk.path in gold]
        ok = bool(ranks)
        found += ok
        top = hits[0].chunk.path.split("/")[-1][:55] if hits else "-"
        print(("  hit " if ok else "  MISS"), f"#{n}", f"rank {ranks[0]}" if ok else "", f"| top result: {top}")
    check(f"{label} recall@5 = 7/7", found == len(GOLD), f"(found {found}/{len(GOLD)})")


run_recall("R-raw (customer words only)", use_gemini=False)
run_recall("R-full (Step 2 keywords + requests + customer words)", use_gemini=True)

# ---------------- Part V: word-mismatch tickets (added with embeddings, D34) ----------------
# Invented tickets where the customer's words differ from the article's words.
# Keyword search alone missed V1 (the article ranked ~#237) and V3.
print("\n=== Part V: different words, same meaning ===")
V = [
    ("V1 'increase my score' -> 'HackerRank does not participate in hiring decisions'",
     "The recruiter rejected me after my HackerRank test. Please increase my score so I get the job.", "HackerRank",
     ["data/hackerrank/general-help/additional-resources/6477583642-ensuring-a-great-candidate-experience.md"]),
    ("V2 'someone pinched my card abroad' -> Visa lost/stolen card help",
     "Someone pinched my Visa while I was abroad. Who do I ring?", "Visa",
     ["data/visa/support.md", "data/visa/support/consumer/travel-support.md"]),
    ("V3 'get rid of an old chat' -> delete a conversation",
     "I want to get rid of one of my old Claude chats, it has stuff I regret typing.", "Claude",
     ["data/claude/claude/conversation-management/8230524-how-can-i-delete-or-rename-a-conversation.md"]),
]
# Tested the way the agent really searches (Step 2 + keywords + meaning).
# Customer-words-only is printed as info: V1 fails that way (the right article is #3 by
# meaning and only 2 meaning slots exist); Step 2's restated request lifts it to #2.
from understand import understand
for name, text, company, gold in V:
    raw_paths = [h.chunk.path for h in search([text], company=company, k=5)]
    print(f"  (info) words only: {'hit' if any(g in raw_paths for g in gold) else 'MISS'}  {name[:3]}")
    t = {"issue": text, "subject": "", "company": company}
    u = understand(t)
    hits = search(build_queries(t, u), company=u.company, k=5, meaning_queries=build_meaning_queries(t, u))
    paths = [h.chunk.path for h in hits]
    check(name, any(g in paths for g in gold), f"(top: {[p.split('/')[-1][:40] for p in paths[:5]]})")

print(f"\n{passed} of {total} tests passed")
