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

    selected = [int(np.argmax(scores))]

    while len(selected) < min(sentences, len(parts)):
        similarity = (vectors @ vectors[selected].T).max(axis=1)
        adjusted_scores = scores - 0.3 * similarity
        adjusted_scores[selected] = -np.inf
        selected.append(int(np.argmax(adjusted_scores)))

    return " ".join(parts[i] for i in sorted(selected))