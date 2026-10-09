# Paleidimas: python recommender.py
# Python 3.13.14
# pandas 3.0.3
# scikit-learn 1.9.1

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def popularity_baseline(k=5):
    return (
        df.sort_values("downloads", ascending=False)
        [["title", "author", "downloads"]]
        .head(k)
        .reset_index(drop=True)
    )

# 1. Duomenų nuskaitymas ir valymas
df = pd.read_csv("books_gutenberg_4000.csv")

df["title"] = df["title"].fillna("").str.strip()
df = df[df["title"] != ""]
df = df.drop_duplicates(subset="title").reset_index(drop=True)

df["subjects"] = df["subjects"].fillna("")
df["bookshelves"] = df["bookshelves"].fillna("")


# 2. Tekstinis laukas
df["text"] = (
    df["subjects"].str.strip()
    + " "
    + df["bookshelves"].str.strip()
).str.strip()

empty_texts = (df["text"] == "").sum()


# 3. sukuriama TF-IDF matrica (2577 pozymiai)
vectorizer = TfidfVectorizer(
    stop_words="english",
    min_df=2,
    max_features=5000
)

tfidf_matrix = vectorizer.fit_transform(df["text"])

# Pakeistas modelis: c modeliui subjects suteikiamas dvigubas svoris, nes jis svarbesnis pozymis
df["text_changed"] = (
    df["subjects"].str.strip()
    + " "
    + df["subjects"].str.strip()
    + " "
    + df["bookshelves"].str.strip()
).str.strip()

vectorizer_changed = TfidfVectorizer(
    stop_words="english",
    min_df=2,
    max_features=5000
)

tfidf_matrix_changed = vectorizer_changed.fit_transform(
    df["text_changed"]
)

# 4. Rekomendavimo funkcija
def recommend_with_matrix(title, matrix, k=5):
    matches = df.index[
        df["title"].str.lower() == title.strip().lower()
    ].tolist()

    if not matches:
        print(f"Knyga nerasta: {title}")
        return None

    query_index = matches[0]
    # palyginimas su visomis knygomis
    similarities = cosine_similarity(
        matrix[query_index],
        matrix
    ).flatten()

    # Pačios knygos nerekomenduojame
    similarities[query_index] = -1

    best_indices = similarities.argsort()[::-1][:k]

    results = df.loc[
        best_indices,
        ["title", "author"]
    ].copy()

    results["similarity"] = similarities[best_indices]

    return results.reset_index(drop=True)

# Galutinė rekomendavimo funkcija naudoja C modelį
def recommend(title, k=5):
    return recommend_with_matrix(
        title,
        tfidf_matrix_changed,
        k
    )

def recommend_new_subjects(subjects, k=5):
    # Subjects kartojami du kartus, kaip C modelyje
    query_text = subjects + " " + subjects

    # Naudojamas jau išmokytas vectorizer – modelis nepermokomas
    query_vector = vectorizer_changed.transform([query_text])

    similarities = cosine_similarity(
        query_vector,
        tfidf_matrix_changed
    ).flatten()

    best_indices = similarities.argsort()[::-1][:k]

    results = df.loc[
        best_indices,
        ["title", "author"]
    ].copy()

    results["similarity"] = similarities[best_indices]

    return results.reset_index(drop=True)

# 5. Penkios užklausos
query_titles = [
    "The Essays of Arthur Schopenhauer; Counsels and Maxims",
    "The Silent Barrier",
    "Confessions of St. Augustine",
    "The Press-Gang Afloat and Ashore",
    "The Bābur-nāma in English (Memoirs of Bābur)"
]

print("Knygų po valymo:", len(df))
print("Tuščių tekstinių laukų:", empty_texts)
print("TF-IDF matricos dydis:", tfidf_matrix.shape)

print("\nA – POPULIARUMO BAZINIS MODELIS")
print(popularity_baseline().to_string(index=False))

print("\nB – PRADINIS TF-IDF MODELIS")

for title in query_titles:
    print(f"\nUžklausa: {title}")

    result = recommend_with_matrix(title, tfidf_matrix)

    if result is not None:
        print(result.to_string(index=False))

print("\nC – PAKEISTAS TF-IDF MODELIS")

for title in query_titles:
    print(f"\nUžklausa: {title}")

    result = recommend_with_matrix(title, tfidf_matrix_changed)

    if result is not None:
        print(result.to_string(index=False))


# Paprastas bandymas gynimui
test_title = "The Silent Barrier"

test_result = recommend(test_title)

print("\nBandomos knygos rekomendacijos:")

if test_result is not None:
    print(test_result.to_string(index=False))
