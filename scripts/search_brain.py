#!/usr/bin/env python3
"""Search Diego Abreu's bundled YouTube Brain (`brain/chunks.json`) without MCP."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

SPANISH_STOPWORDS = frozenset(
    {
        "a", "al", "algo", "algunas", "algunos", "ante", "antes", "como", "con",
        "contra", "cual", "cuando", "de", "del", "desde", "donde", "dos", "el",
        "ella", "ellas", "ellos", "en", "entre", "era", "es", "esa", "esas",
        "ese", "eso", "esos", "esta", "estas", "este", "esto", "estos", "fue",
        "ha", "hace", "hasta", "hay", "la", "las", "le", "les", "lo", "los",
        "mas", "me", "mi", "mis", "mucho", "muy", "nada", "ni", "no", "nos",
        "o", "os", "otra", "otro", "para", "pero", "por", "porque", "que",
        "quien", "se", "sea", "ser", "si", "sin", "sobre", "son", "su", "sus",
        "tal", "tambien", "te", "tengo", "ti", "tiene", "tienen", "todo",
        "todos", "tu", "tus", "un", "una", "unas", "uno", "unos", "y", "ya",
        "yo",
    }
)


def normalize_tokens(text: str) -> list[str]:
    """Lowercase, strip accents, apply light plural stemming, extract >=2-char tokens."""
    decomposed = unicodedata.normalize("NFD", text.lower())
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    tokens = []
    for tok in re.findall(r"[a-z0-9]+", stripped):
        if len(tok) < 2:
            continue
        if len(tok) > 5 and tok.endswith("es"):
            tok = tok[:-2]
        elif len(tok) > 4 and tok.endswith("s"):
            tok = tok[:-1]
        tokens.append(tok)
    return tokens


def format_timestamp(seconds: float) -> str:
    """Format seconds as MM:SS or H:MM:SS."""
    total = max(0, int(seconds))
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def bm25_search(
    chunks: list[dict],
    query: str,
    limit: int,
    offset: int,
) -> tuple[int, list[dict]]:
    """Rank chunks using BM25 over body text plus a modest title-match boost."""
    raw_q_tokens = normalize_tokens(query)
    q_tokens = [t for t in raw_q_tokens if t not in SPANISH_STOPWORDS] or raw_q_tokens
    q_unique = list(dict.fromkeys(q_tokens))
    if not q_unique:
        return 0, []

    doc_tokens: list[list[str]] = []
    title_tokens_list: list[set[str]] = []
    df: Counter[str] = Counter()

    for chunk in chunks:
        toks = normalize_tokens(chunk.get("text", ""))
        doc_tokens.append(toks)
        title_tokens_list.append(set(normalize_tokens(chunk.get("title", ""))))
        for term in set(toks):
            if term in q_unique:
                df[term] += 1

    n_docs = len(chunks)
    if n_docs == 0:
        return 0, []
    avgdl = sum(len(t) for t in doc_tokens) / n_docs or 1.0
    k1 = 1.5
    b = 0.75

    scored: list[tuple[float, dict]] = []
    for chunk, toks, t_set in zip(chunks, doc_tokens, title_tokens_list):
        if not toks:
            continue
        tf = Counter(toks)
        dl = len(toks)
        score = 0.0
        matched_terms = 0
        for term in q_unique:
            freq = tf.get(term, 0)
            in_title = term in t_set
            if freq == 0 and not in_title:
                continue
            matched_terms += 1
            n_q = df.get(term, 0)
            idf = math.log(1.0 + (n_docs - n_q + 0.5) / (n_q + 0.5))
            if freq > 0:
                denom = freq + k1 * (1.0 - b + b * (dl / avgdl))
                score += idf * (freq * (k1 + 1.0)) / denom
            if in_title:
                score += 0.5 * idf
        if score > 0.0:
            coverage = matched_terms / len(q_unique)
            scored.append((score * (0.5 + 0.5 * coverage), chunk))

    scored.sort(key=lambda item: item[0], reverse=True)
    page = [item[1] for item in scored[offset : offset + limit]]
    return len(scored), page


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    default_brain = Path(__file__).resolve().parent.parent / "brain" / "chunks.json"
    parser = argparse.ArgumentParser(
        description="Search Diego Abreu's bundled local Brain passages."
    )
    parser.add_argument("query", help="Spoken-style search query in Spanish.")
    parser.add_argument("--limit", type=int, default=8, help="Passages to return (1-25).")
    parser.add_argument("--offset", type=int, default=0, help="Result offset for paging.")
    parser.add_argument("--brain", type=Path, default=default_brain, help="Path to chunks.json.")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown.")
    args = parser.parse_args()

    if not args.brain.is_file():
        print(f"Error: Brain file not found at {args.brain}", file=sys.stderr)
        return 1

    limit = max(1, min(25, args.limit))
    offset = max(0, args.offset)
    data = json.loads(args.brain.read_text(encoding="utf-8"))
    chunks = data.get("chunks", [])
    total, matches = bm25_search(chunks, args.query, limit=limit, offset=offset)

    if args.json:
        print(json.dumps({"total": total, "matches": matches}, ensure_ascii=False, indent=2))
        return 0

    print(f"{len(matches)} of {total} passages from bundled Diego Abreu Brain matching {args.query!r}\n")
    for ch in matches:
        start = int(ch.get("startSeconds", 0))
        ts = format_timestamp(start)
        vid = ch.get("videoId", "")
        title = ch.get("title", vid)
        print(f"### {title} [{ts}]")
        print(f"https://www.youtube.com/watch?v={vid}&t={start}s\n")
        print(ch.get("text", "").strip())
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
