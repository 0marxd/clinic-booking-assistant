from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.db import connect

def retrieve(query: str, limit: int = 4):
    with connect() as conn:
        rows = conn.execute("SELECT source, content FROM chunks").fetchall()
    if not rows:
        return []
    docs = [r["content"] for r in rows]
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), lowercase=True)
    matrix = vectorizer.fit_transform(docs + [query])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).ravel()
    terms = set(query.lower().split())
    ranked = []
    for i, row in enumerate(rows):
        overlap = len(terms.intersection(set(docs[i].lower().split()))) / max(len(terms), 1)
        score = 0.8 * float(scores[i]) + 0.2 * overlap
        ranked.append((score, row["source"], row["content"]))
    ranked.sort(reverse=True, key=lambda item: item[0])
    return [{"score": s, "source": src, "content": body}
            for s, src, body in ranked[:limit]]
