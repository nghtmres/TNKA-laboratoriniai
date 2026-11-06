import numpy as np

from text_units import sentences as split_sentences


def extractive(text, encode, sentences=2):
    parts = split_sentences(text)
    if not parts or sentences <= 0:
        return ""

    vectors = np.asarray(encode(parts))
    center = vectors.mean(axis=0)
    length = np.linalg.norm(center)
    if length > 0:
        center = center / length

    scores = vectors @ center
    ranked = np.argsort(-scores, kind="stable")
    selected = sorted(ranked[:sentences])

    return " ".join(parts[i] for i in selected)