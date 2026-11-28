"""Small, dependency-free lexical retrieval over the project knowledge base."""

from pathlib import Path
import re

KNOWLEDGE_DIR = Path(__file__).resolve().parents[1] / "knowledge"
TOKEN_RE = re.compile(r"[a-z0-9]+", re.IGNORECASE)


def _passages():
    for path in sorted(KNOWLEDGE_DIR.glob("*.md")):
        if path.name.lower() in {"readme.md", "sources.md"}:
            continue
        text = path.read_text(encoding="utf-8")
        chunks = re.split(r"\n(?=#{1,3} )", text)
        for chunk in chunks:
            chunk = chunk.strip()
            if chunk:
                title = next((line.lstrip("# ").strip() for line in chunk.splitlines() if line.startswith("#")), path.stem)
                yield {"source": path.name, "title": title, "text": chunk[:1600]}


def search_knowledge(query: str):
    """Return a few lexical matches with source labels, or an empty list."""
    terms = {token.lower() for token in TOKEN_RE.findall(query) if len(token) > 2}
    if not terms:
        return {"matches": [], "message": "No searchable terms were provided."}
    ranked = []
    for passage in _passages():
        body = passage["text"].lower()
        title = passage["title"].lower()
        score = sum(body.count(term) + 2 * title.count(term) for term in terms)
        if score:
            ranked.append((score, passage))
    ranked.sort(key=lambda item: item[0], reverse=True)
    matches = [
        {"title": item["title"], "source": item["source"], "text": item["text"]}
        for _, item in ranked[:3]
    ]
    return {"matches": matches, "message": "" if matches else "No relevant passage was found in this small knowledge base."}
