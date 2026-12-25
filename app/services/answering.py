from app.services.retrieval import retrieve
from app.core.config import MIN_RETRIEVAL_SCORE

def answer_question(message: str, language: str):
    hits = retrieve(message)
    if not hits or hits[0]["score"] < MIN_RETRIEVAL_SCORE:
        fallback = ("مش لاقي إجابة مؤكدة في مستندات العيادة. من فضلك تواصل مع الاستقبال."
                    if language == "ar" else
                    "I couldn't find a reliable answer in the clinic documents. Please contact reception.")
        return {"answer": fallback, "grounded": False, "sources": []}
    selected = [h for h in hits if h["score"] >= MIN_RETRIEVAL_SCORE]
    # Extractive response: no unsupported medical or clinic claims are generated.
    answer = "\n\n".join(h["content"] for h in selected[:2])
    return {"answer": answer, "grounded": True,
            "sources": [{"source": h["source"], "excerpt": h["content"][:220]} for h in selected]}
