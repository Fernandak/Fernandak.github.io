"""Offline deterministic lexical retrieval baseline for a future RAG evaluation."""
from collections import Counter
import json
import math
from pathlib import Path
import re
import unicodedata

def tokens(text):
    normalized = unicodedata.normalize("NFKD", text.casefold())
    return re.findall(r"[a-z0-9]+", "".join(c for c in normalized if not unicodedata.combining(c)))

def rank(documents, query, method):
    if method not in ("overlap", "tfidf"):
        raise ValueError("Unknown retrieval method")
    query_counts = Counter(tokens(query))
    counts = {doc["id"]: Counter(tokens(doc["text"])) for doc in documents}
    df = Counter(term for terms in counts.values() for term in terms)
    weights = {term: 1 + math.log((1 + len(counts)) / (1 + frequency)) for term, frequency in df.items()}
    q = {term: n * weights[term] for term, n in query_counts.items() if term in weights}
    qnorm = math.sqrt(sum(v * v for v in q.values()))
    scored = []
    for doc_id, words in counts.items():
        if method == "overlap":
            score = len(query_counts.keys() & words.keys())
        else:
            vector = {term: n * weights[term] for term, n in words.items()}
            norm = math.sqrt(sum(v * v for v in vector.values()))
            score = sum(v * vector.get(term, 0) for term, v in q.items()) / (qnorm * norm) if qnorm and norm else 0
        if score > 0:
            scored.append((doc_id, score))
    return [doc_id for doc_id, _ in sorted(scored, key=lambda item: (-item[1], item[0]))]

def metrics(results, relevant, k=3):
    if not relevant or k <= 0 or len(results) != len(set(results)):
        raise ValueError("Invalid evaluation input")
    hits = [i for i, doc in enumerate(results[:k], 1) if doc in relevant]
    return {"recall": len(hits) / len(relevant), "mrr": 1 / hits[0] if hits else 0.0}

def validate(dataset):
    ids = [d["id"] for d in dataset["documents"]]
    qids = [q["id"] for q in dataset["queries"]]
    if not ids or not qids or len(set(ids)) != len(ids) or len(set(qids)) != len(qids):
        raise ValueError("Missing or duplicate fixture IDs")
    for query in dataset["queries"]:
        relevant = query["relevant"]
        if not relevant or len(set(relevant)) != len(relevant) or not set(relevant) <= set(ids):
            raise ValueError("Invalid relevance labels")
        if query["lang"] not in ("pt", "en"):
            raise ValueError("Invalid fixture language")

def evaluate(dataset):
    validate(dataset)
    results = {}
    for method in ("overlap", "tfidf"):
        rows = []
        for query in dataset["queries"]:
            hits = rank(dataset["documents"], query["text"], method)[:3]
            rows.append({"id": query["id"], "language": query["lang"], "ranked": hits, **metrics(hits, set(query["relevant"]))})
        results[method] = {"recall@3": round(sum(r["recall"] for r in rows) / len(rows), 6),
                           "mrr@3": round(sum(r["mrr"] for r in rows) / len(rows), 6),
                           "queries": rows}
    return {"fixture_documents": len(dataset["documents"]), "fixture_queries": len(dataset["queries"]),
            "scope": "synthetic lexical baseline; no LLM or real-world performance claim", "results": results}

if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("dataset.json").read_text(encoding="utf-8"))
    print(json.dumps(evaluate(data), ensure_ascii=False, sort_keys=True, indent=2))
