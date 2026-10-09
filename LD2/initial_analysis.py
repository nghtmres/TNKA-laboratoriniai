# Paleidimas: python initial_analysis.py

import pandas as pd

RANDOM_SEED = 42

df = pd.read_csv("books_gutenberg_4000.csv")

# Sutvarkome pavadinimus
before = len(df)
df["title"] = df["title"].fillna("").str.strip()

# Pašaliname tuščius ir pasikartojančius pavadinimus
empty_titles = (df["title"] == "").sum()
df = df[df["title"] != ""]
duplicates = df.duplicated(subset="title").sum()
df = df.drop_duplicates(subset="title").reset_index(drop=True)

print("Pradinis kiekis:", before)
print("Tušti pavadinimai:", empty_titles)
print("Pasikartojantys pavadinimai:", duplicates)
print("Po valymo:", len(df))

# 15 knygų pradinei apžiūrai
candidates = df.sample(n=15, random_state=RANDOM_SEED)

print("\n15 peržiūrimų knygų:")
print(candidates[
    ["title", "author", "subjects", "bookshelves"]
].to_string(index=False))

# Iš tų pačių 15 atkartojamai parenkame 5 užklausas
queries = candidates.sample(
    n=5,
    random_state=RANDOM_SEED + 1
)

print("\n5 pasirinktos užklausų knygos:")
print(queries[
    ["title", "author", "subjects", "bookshelves"]
].to_string(index=False))