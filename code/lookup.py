r"""
lookup.py: Step 4 (LOOK UP), the "librarian" (the R in RAG).

Job: given a ticket (and Step 2's understanding of it), find the few most
relevant pieces of the 774 help articles.

How it works:
  1. LOAD      every article once at start-up (skipping the 4 index.md tables of contents).
  2. CHUNK     each article into section-sized pieces, each carrying its label
               (title, link, company, breadcrumbs).
  3. INDEX     all chunks with BM25 keyword scoring, and every article with a
               "meaning vector" (embeddings, cached in cache/).
  4. SEARCH    keywords once per request/phrase + meaning once per ticket; the lists
               take turns filling the top 5, max 2 chunks per article.

Try it:  .venv\Scripts\python.exe code\lookup.py "my visa card was stolen in india"
"""

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

from rank_bm25 import BM25Okapi

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data"

MAX_CHUNK_CHARS = 1500   # E4: cap so one giant table can't swamp the results
MIN_SECTION_CHARS = 300  # tiny sections get merged with the next one
TOP_K = 5
MAX_PER_ARTICLE = 2      # E5

COMPANY_BY_FOLDER = {"hackerrank": "HackerRank", "claude": "Claude", "visa": "Visa"}


@dataclass
class Chunk:
    path: str                 # e.g. data/visa/support.md
    company: str              # HackerRank | Claude | Visa
    title: str
    url: str                  # the real help-center link ("" if the article has none)
    breadcrumbs: list[str] = field(default_factory=list)
    text: str = ""            # title + section heading + section text (E2)


@dataclass
class Hit:
    chunk: Chunk
    score: float              # E9: how well it matched; Step 5 uses it to spot "nothing relevant"


# ---------------- 1. LOAD ----------------

def read_file(path: Path) -> str:
    # Windows refuses paths longer than 260 characters; 10 of our articles have
    # names that long. The "\\?\" prefix tells Windows to allow long paths.
    full = str(path.resolve())
    if sys.platform == "win32":
        full = "\\\\?\\" + full
    with open(full, encoding="utf-8") as f:
        return f.read()


def split_frontmatter(text: str) -> tuple[dict, str]:
    """The info block at the top of each article, between two '---' lines."""
    meta = {"title": "", "url": "", "breadcrumbs": []}
    if not text.startswith("---"):
        return meta, text
    end = text.find("\n---", 3)
    if end == -1:
        return meta, text
    for line in text[3:end].splitlines():
        if line.startswith("title:"):
            meta["title"] = line.split(":", 1)[1].strip().strip('"')
        elif line.startswith("source_url:"):
            meta["url"] = line.split(":", 1)[1].strip().strip('"')
        elif line.strip().startswith("- ") and meta is not None:
            meta["breadcrumbs"].append(line.strip()[2:].strip('"'))
    return meta, text[end + 4:]


# ---------------- 2. CHUNK ----------------

def split_long(text: str, limit: int) -> list[str]:
    """Cut text into pieces no longer than `limit`, preferring paragraph breaks."""
    pieces, current = [], ""
    for para in text.split("\n\n"):
        while len(para) > limit:                    # one enormous paragraph (e.g. a table)
            pieces.append(para[:limit])
            para = para[limit:]
        if len(current) + len(para) + 2 > limit and current:
            pieces.append(current)
            current = ""
        current = f"{current}\n\n{para}" if current else para
    if current.strip():
        pieces.append(current)
    return pieces


def chunk_article(path: Path) -> list[Chunk]:
    meta, body = split_frontmatter(read_file(path))
    body = re.sub(r"^_Last (updated|modified):.*_$", "", body, flags=re.M)   # noise line
    rel = path.relative_to(PROJECT).as_posix()
    company = COMPANY_BY_FOLDER[path.relative_to(DATA).parts[0]]
    title = meta["title"] or path.stem

    # Split at headings ("# ...", "## ..."), then merge tiny sections into the next one.
    sections, current = [], ""
    for part in re.split(r"(?m)^(?=#{1,6} )", body):
        current += part
        if len(current) >= MIN_SECTION_CHARS:
            sections.append(current)
            current = ""
    if current.strip():
        sections.append(current)

    ARTICLE_TEXT[rel] = f"{title}\n{body.strip()}"   # kept whole for "show the whole article"

    # The title is added on top of every piece (E2), so leave room for it inside the cap.
    limit = MAX_CHUNK_CHARS - len(title) - 1
    chunks = []
    for section in sections:
        for piece in split_long(section.strip(), limit):
            chunks.append(Chunk(rel, company, title, meta["url"], meta["breadcrumbs"],
                                text=f"{title}\n{piece}"))
    return chunks


ARTICLE_TEXT: dict[str, str] = {}   # path -> whole article text (title + body)


def load_chunks() -> list[Chunk]:
    chunks = []
    for path in sorted(DATA.rglob("*.md")):
        if path.name == "index.md":       # E3: tables of contents match everything
            continue
        chunks.extend(chunk_article(path))
    return chunks


# ---------------- 3. INDEX ----------------

STOPWORDS = set("""a an the and or but if of to in on at by for with from as is are was were be been
being it its this that these those i me my we our you your he she they them their what which who
how when where why can could would should will do does did have has had not no so than then there
here into about please hi hello thanks thank also just any all some""".split())


def tokenize(text: str) -> list[str]:
    """Lowercase, split into words, drop filler words, and crudely merge plurals (cards -> card)."""
    words = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w in STOPWORDS:
            continue
        if len(w) > 4 and w.endswith("ies"):
            w = w[:-3] + "y"
        elif len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
            w = w[:-1]
        words.append(w)
    return words


CHUNKS = load_chunks()
_INDEX = BM25Okapi([tokenize(c.text) for c in CHUNKS])


# ---------------- 4. SEARCH ----------------

def build_queries(ticket: dict, understanding=None) -> list[str]:
    """E6 + E7: one search per request (Step 2 keywords + the request), the alternative
    phrasings from Step 2, plus the customer's own words."""
    queries = []
    if understanding is not None:
        # Each request is searched on its own. (Bug fixed: gluing the shared keywords onto
        # every request pulled a second question's search toward the first question's topic.)
        queries.extend(r for r in understanding.requests if r.strip())
        if understanding.search_query.strip():
            queries.append(understanding.search_query)
        # Query expansion: other ways a help article might word the same topic
        # (fixes misses where the customer and the article use different words).
        queries.extend(q for q in understanding.alternative_queries if q.strip())
    queries.append(f"{ticket.get('subject', '')} {ticket['issue']}".strip())
    return queries


def build_meaning_queries(ticket: dict, understanding=None) -> list[str]:
    """D34: meaning search works best on whole sentences: the customer's own message and
    Step 2's restated requests. (The keyword-style phrases are for keyword search only;
    adding them to meaning search pushed the right article from #2 down to #32 in a test.)"""
    queries = [r for r in understanding.requests if r.strip()] if understanding is not None else []
    queries.append(f"{ticket.get('subject', '')} {ticket['issue']}".strip())
    return queries


# ---------------- 3b. MEANING INDEX (embeddings, D34) ----------------
# Keyword search fails when the customer and the article use different words
# ("increase my score" vs "HackerRank does not participate in hiring decisions").
# So each ARTICLE also gets a "meaning vector": a list of 768 numbers from Gemini's
# embedding model; texts with similar meaning get similar vectors.
# We embed whole articles (770 items), not the 6,135 chunks: ~8x cheaper, and an
# article's title + opening says what it is about. Vectors are saved in cache/ so
# this costs API calls only on the very first run (or when an article changes).

CACHE_FILE = PROJECT / "cache" / "embeddings.npz"
EMBED_CHARS = 1000            # title + breadcrumbs + the first 1,000 characters of the article
                              # (cut from 2,000: the free key allows 30,000 tokens/minute)
MIN_SIMILARITY = 0.65         # junk text scores up to 0.64, real matches 0.655+ (calibrated, see D34)

ARTICLE_PATHS = sorted(ARTICLE_TEXT)
_CHUNKS_OF: dict[str, list[int]] = {}
for _i, _c in enumerate(CHUNKS):
    _CHUNKS_OF.setdefault(_c.path, []).append(_i)
_vectors = None               # loaded on first use, so plain keyword tests need no API calls


def _embed_input(path: str) -> str:
    c = CHUNKS[_CHUNKS_OF[path][0]]
    return f"{' > '.join(c.breadcrumbs)}\n{ARTICLE_TEXT[path][:EMBED_CHARS]}"


def article_vectors():
    """One meaning vector per article (rows in ARTICLE_PATHS order), from the cache when possible."""
    global _vectors
    if _vectors is not None:
        return _vectors
    import hashlib
    import numpy as np
    from llm import EMBED_DIMS, EMBED_MODEL, embed_texts

    texts = [_embed_input(p) for p in ARTICLE_PATHS]
    # Each vector is stored under a fingerprint of (model, size, exact text): if an article
    # changes, only that article is embedded again.
    keys = [hashlib.sha1(f"{EMBED_MODEL}|{EMBED_DIMS}|{t}".encode()).hexdigest() for t in texts]
    saved = {}
    if CACHE_FILE.exists():
        data = np.load(CACHE_FILE)
        saved = dict(zip(data["keys"].tolist(), data["vectors"]))
    missing = [i for i, key in enumerate(keys) if key not in saved]
    if missing:
        print(f"  (embedding {len(missing)} articles, one-time, a few minutes...)")
        CACHE_FILE.parent.mkdir(exist_ok=True)
        for start in range(0, len(missing), 50):          # save after every 50, so a crash loses little
            part = missing[start:start + 50]
            for i, v in zip(part, embed_texts([texts[i] for i in part], "RETRIEVAL_DOCUMENT")):
                saved[keys[i]] = np.array(v, dtype=np.float32)
            done = [key for key in keys if key in saved]
            np.savez(CACHE_FILE, keys=np.array(done), vectors=np.array([saved[key] for key in done]))
            print(f"    {len(done)}/{len(keys)} articles embedded")
    m = np.array([saved[key] for key in keys], dtype=np.float32)
    _vectors = m / np.linalg.norm(m, axis=1, keepdims=True)    # unit length: dot product = similarity
    return _vectors


QUERY_CACHE_FILE = PROJECT / "cache" / "query_embeddings.npz"
_query_cache: dict | None = None
_meaning_off = False          # set after a daily-quota error: skip meaning search for the rest of the run


def _query_vectors(queries: list[str]):
    """Query vectors, saved too: the free key allows only 1,000 embedded texts per day, and
    test runs repeat the same tickets (D42)."""
    global _query_cache
    import hashlib
    import numpy as np
    from llm import EMBED_DIMS, EMBED_MODEL, embed_texts

    if _query_cache is None:
        _query_cache = {}
        if QUERY_CACHE_FILE.exists():
            data = np.load(QUERY_CACHE_FILE)
            _query_cache = dict(zip(data["keys"].tolist(), data["vectors"]))
    keys = [hashlib.sha1(f"{EMBED_MODEL}|{EMBED_DIMS}|Q|{q}".encode()).hexdigest() for q in queries]
    missing = [i for i, key in enumerate(keys) if key not in _query_cache]
    if missing:
        for i, v in zip(missing, embed_texts([queries[i] for i in missing], "RETRIEVAL_QUERY")):
            _query_cache[keys[i]] = np.array(v, dtype=np.float32)
        QUERY_CACHE_FILE.parent.mkdir(exist_ok=True)
        np.savez(QUERY_CACHE_FILE, keys=np.array(list(_query_cache)),
                 vectors=np.array(list(_query_cache.values())))
    return np.array([_query_cache[key] for key in keys], dtype=np.float32)


def meaning_scores(queries: list[str]) -> dict[str, float]:
    """For each article: its AVERAGE similarity to the queries (cosine, -1..1).
    Average, not best: an article must fit the whole ticket, not just one phrase (D34)."""
    import numpy as np

    q = _query_vectors(queries)
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    best = (article_vectors() @ q.T).mean(axis=1)
    return dict(zip(ARTICLE_PATHS, best.tolist()))


def search(queries: list[str], company: str = "None", k: int = TOP_K,
           meaning_queries: list[str] | None = None, use_meaning: bool = True) -> list[Hit]:
    """Keyword search (one list per query) + meaning search (one list), taking turns."""
    scores = [[float(s) for s in _INDEX.get_scores(tokenize(q))] for q in queries]
    global _meaning_off
    meaning = {}
    if use_meaning and not _meaning_off:
        try:
            meaning = meaning_scores(meaning_queries or queries)
        except Exception as error:      # no internet / API trouble: keyword search still works
            print(f"  (meaning search unavailable, using keywords only: {str(error)[:80]})")
            if "daily quota" in str(error):
                _meaning_off = True     # don't retry (and wait) on every ticket

    def meaning_list(allowed_company):
        """Articles ranked by meaning. Each is shown through its best keyword-matching piece
        (or its first piece if no words match)."""
        out = []
        for path, sim in sorted(meaning.items(), key=lambda x: x[1], reverse=True):
            if sim < MIN_SIMILARITY:
                break
            idx = _CHUNKS_OF[path]
            if allowed_company and CHUNKS[idx[0]].company != allowed_company:
                continue
            best = max(idx, key=lambda i: max(sc[i] for sc in scores))
            out.append((best, sim))
            if len(out) == 50:
                break
        return out

    def ranked(allowed_company):
        # Each keyword query gets its own ranked list...
        keyword_lists = []
        for sc in scores:
            order = sorted(range(len(CHUNKS)), key=lambda i: sc[i], reverse=True)
            keyword_lists.append([(i, sc[i]) for i in order[:200]
                                  if sc[i] > 0                      # no matching words at all
                                  and (not allowed_company or CHUNKS[i].company == allowed_company)])
        # ...then the lists take turns, each giving its best item not yet taken, so every request
        # gets a fair share of the k slots. (Bug fixed: before, the query with the highest scores
        # could take all slots and a ticket's second question got none.)
        # The meaning list gets every SECOND turn (keyword 1, meaning, keyword 2, meaning, ...):
        # with 5 slots it gets 2, whatever the number of keyword queries (D34).
        m_list = meaning_list(allowed_company) if meaning else []
        schedule = []
        for kl in keyword_lists:
            schedule.append(kl)
            if m_list:
                schedule.append(m_list)
        if m_list and not keyword_lists:
            schedule.append(m_list)
        cursor = {id(lst): 0 for lst in schedule}
        hits, seen, per_article = [], set(), {}
        while len(hits) < k:
            progress = False
            for lst in schedule:
                if len(hits) == k:
                    break
                pos = cursor[id(lst)]
                while pos < len(lst):                     # this list's best item still allowed
                    i, s = lst[pos]
                    pos += 1
                    c = CHUNKS[i]
                    if i in seen or per_article.get(c.path, 0) >= MAX_PER_ARTICLE:
                        continue
                    seen.add(i)
                    per_article[c.path] = per_article.get(c.path, 0) + 1
                    hits.append(Hit(c, s))
                    progress = True
                    break
                cursor[id(lst)] = pos
            if not progress:
                break
        # Kept in turn order (not re-sorted by score): keyword scores and meaning similarities
        # are on different scales, and gather_sources keeps only the first 4 articles.
        return hits

    # E8: search only the ticket's company; if unknown, or nothing found there, search all three.
    known = company if company in COMPANY_BY_FOLDER.values() else None
    hits = ranked(known)
    if known and not hits:
        hits = ranked(None)
    return hits


# ---------------- 5. GATHER (what Gemini gets to read) ----------------
# Small pieces are good for FINDING, but a piece alone can lose its context
# (e.g. "delete conversations in bulk" without the "delete one conversation"
# section right next to it). So Gemini reads the WHOLE article when it is short
# enough, and only the found pieces when the article is very long.
# (Technique name: parent-document retrieval.)

# 680 of 770 articles are this size or smaller. Raised from 8,000 (571 articles) because the
# main Visa support page (11,343 chars, holds the lost-card phone numbers) was only shown as
# excerpts, and the excerpt with the India number was not among them.
WHOLE_ARTICLE_MAX_CHARS = 12000
MAX_SOURCES = 4                  # at most 4 different articles per ticket


@dataclass
class Source:
    path: str
    company: str
    title: str
    url: str
    breadcrumbs: list[str]
    text: str
    whole: bool        # True = full article, False = only the found pieces


def gather_sources(hits: list[Hit]) -> list[Source]:
    sources, order = {}, []
    for h in hits:                                   # hits are best-first
        p = h.chunk.path
        if p not in sources:
            if len(order) == MAX_SOURCES:
                continue
            order.append(p)
            sources[p] = []
        sources[p].append(h.chunk)
    result = []
    for p in order:
        c = sources[p][0]
        full = ARTICLE_TEXT[p]
        if len(full) <= WHOLE_ARTICLE_MAX_CHARS:
            text, whole = full, True
        else:
            text, whole = "\n...\n".join(ch.text for ch in sources[p]), False
        result.append(Source(p, c.company, c.title, c.url, c.breadcrumbs, text, whole))
    return result


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "my visa card was stolen in india"
    print(f"{len(CHUNKS)} chunks from {len({c.path for c in CHUNKS})} articles\n")
    for h in search([query]):
        print(f"{h.score:6.2f}  {h.chunk.company:10} {h.chunk.path}")
