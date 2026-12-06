r"""
llm.py: the one place that talks to Gemini.

Every step that needs Gemini (Step 2 UNDERSTAND, Step 5 DECIDE, Step 6 WRITE)
calls `ask_gemini`, so the key handling, model choice, seed and the
rate-limit retry live in one place instead of being copied around.
"""

import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

PROJECT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT / ".env")

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
SEED = 42  # same seed every run -> more repeatable answers (D11)

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def user_turn(text: str) -> types.Content:
    return types.Content(role="user", parts=[types.Part(text=text)])


def model_turn(text: str) -> types.Content:
    return types.Content(role="model", parts=[types.Part(text=text)])


def ask_gemini(instructions: str, contents: list[types.Content], form: type[BaseModel],
               temperature: float | None = None) -> BaseModel:
    """Send instructions + conversation, and get back the filled-in `form` (structured output)."""
    config = types.GenerateContentConfig(
        system_instruction=instructions,
        response_mime_type="application/json",
        response_schema=form,
        temperature=temperature,   # None = model default (D11)
        seed=SEED,
    )
    # Free API keys allow only a few calls per minute. If we hit that limit,
    # wait and try again instead of crashing.
    for attempt in range(5):
        try:
            reply = _client.models.generate_content(model=MODEL, contents=contents, config=config)
            return form.model_validate_json(reply.text)
        except Exception as error:
            busy = any(s in str(error) for s in ("429", "RESOURCE_EXHAUSTED", "503", "UNAVAILABLE"))
            if attempt == 4 or not busy:
                raise
            wait = 15 * (attempt + 1)
            print(f"  (rate limit / busy, waiting {wait}s...)")
            time.sleep(wait)


# ---------------- embeddings (meaning search, D34) ----------------
EMBED_MODEL = "gemini-embedding-001"   # gemini-embedding-2 failed our batch test (returned 1 vector for 3 texts)
EMBED_DIMS = 768                       # smaller vectors: same ranking quality for our size, 4x less storage
EMBED_BATCH = 100                      # the API accepts at most 100 texts per call
# Free keys may embed only 30,000 tokens per minute. We estimate tokens as characters / 3
# (on the safe side) and keep each call, and each minute, under ~24,000.
TOKENS_PER_MINUTE = 24000


class DailyQuotaError(RuntimeError):
    """The free key's daily embedding allowance is used up."""


def embed_texts(texts: list[str], task_type: str) -> list[list[float]]:
    """Turn texts into 'meaning vectors'. task_type: RETRIEVAL_DOCUMENT (articles) or RETRIEVAL_QUERY (tickets)."""
    config = types.EmbedContentConfig(task_type=task_type, output_dimensionality=EMBED_DIMS)
    # Cut the texts into batches small enough for the per-minute limit.
    batches, current, tokens = [], [], 0
    for t in texts:
        est = len(t) // 3 + 1
        if current and (len(current) == EMBED_BATCH or tokens + est > TOKENS_PER_MINUTE):
            batches.append((current, tokens))
            current, tokens = [], 0
        current.append(t)
        tokens += est
    if current:
        batches.append((current, tokens))

    vectors = []
    for n, (batch, tokens) in enumerate(batches):
        for attempt in range(5):
            try:
                reply = _client.models.embed_content(model=EMBED_MODEL, contents=batch, config=config)
                if len(reply.embeddings) != len(batch):
                    raise RuntimeError(f"asked for {len(batch)} vectors, got {len(reply.embeddings)}")
                vectors.extend(e.values for e in reply.embeddings)
                break
            except Exception as error:
                if "PerDay" in str(error):
                    # Daily quota used up (free key: 1,000 texts/day): waiting won't help today.
                    raise DailyQuotaError("embedding daily quota used up (resets at midnight US Pacific)")
                busy = any(s in str(error) for s in ("429", "RESOURCE_EXHAUSTED", "503", "UNAVAILABLE"))
                if attempt == 4 or not busy:
                    raise
                wait = 15 * (attempt + 1)
                print(f"  (rate limit / busy, waiting {wait}s...)")
                time.sleep(wait)
        if n < len(batches) - 1:               # pace ourselves: this batch's share of one minute
            time.sleep(60 * tokens / TOKENS_PER_MINUTE)
    return vectors
