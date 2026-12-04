"""Implement the cosine ranking step used by the local search index."""
import numpy as np

def cosine_rank(query, documents, k=3):
    q = np.asarray(query, dtype=np.float64)
    docs = np.asarray(documents, dtype=np.float64)
    if docs.ndim != 2 or len(docs) == 0:
        return []
    q_norm = np.linalg.norm(q)
    if q_norm == 0.0 or not np.isfinite(q_norm):
        scores = np.zeros(len(docs), dtype=np.float64)
    else:
        q_unit = q / q_norm
        doc_norms = np.linalg.norm(docs, axis=1, keepdims=True)
        safe_norms = np.where(doc_norms == 0.0, 1.0, doc_norms)
        docs_unit = np.where(doc_norms == 0.0, 0.0, docs / safe_norms)
        scores = docs_unit @ q_unit
        scores = np.where(np.isfinite(scores), scores, 0.0)
    order = sorted(range(len(scores)), key=lambda i: (-float(scores[i]), i))
    return [(int(i), float(scores[i])) for i in order[:k]]