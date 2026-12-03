import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

STOP_WORDS = {
    "ar", "kaip", "kokia", "koks", "kokie", "kiek", "galiu", "yra",
    "ir", "į", "per", "man", "jūs", "savo", "tai", "kad", "su", "už"
}


def preprocess(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\sąčęėįšųūž]", "", text)
    tokens = [w for w in text.split() if w not in STOP_WORDS]
    return " ".join(tokens)


class EcommerceFAQChatbot:
    def __init__(self, faq_path: str, threshold: float = 0.32):
        with open(faq_path, "r", encoding="utf-8") as f:
            self.faq_data = json.load(f)

        self.threshold = threshold
        self.corpus = []
        self.meta = []

        for item in self.faq_data:
            for variant in item["variants"]:
                self.corpus.append(preprocess(variant))
                self.meta.append({
                    "intent": item["intent"],
                    "matched_variant": variant,
                    "answer": item["answer"]
                })

        # Simbolių n-gramos žodžių ribose (char_wb) padeda su galūnėmis ir rašybos klaidomis
        self.vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
        self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus)

    def get_response(self, user_query: str) -> tuple[str, float, str]:
        cleaned_query = preprocess(user_query)
        if not cleaned_query:
            return (
                "Atsiprašau, neturiu informacijos šiuo klausimu. Susisiekite su klientų aptarnavimu: pagalba@pavyzdys.lt.",
                0.0,
                "-",
            )

        query_vec = self.vectorizer.transform([cleaned_query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()

        best_idx = int(similarities.argmax())
        best_score = float(similarities[best_idx])
        best_match = self.meta[best_idx]

        if best_score < self.threshold:
            return (
                "Atsiprašau, neturiu informacijos šiuo klausimu. Susisiekite su klientų aptarnavimu: pagalba@pavyzdys.lt.",
                best_score,
                best_match["matched_variant"],
            )

        return best_match["answer"], best_score, best_match["matched_variant"]


def run_benchmark(bot: EcommerceFAQChatbot):
    test_questions = [
        # D1-D5: Tiesioginiai
        "Kiek laiko trunka prekių pristatymas?",
        "Kokia yra pristatymo kaina?",
        "Kaip galiu grąžinti nepatikusią ar netikusią prekę?",
        "Kokie atsiskaitymo ir apmokėjimo būdai galimi?",
        "Ar prekėms suteikiama garantija?",
        # P1-P5: Perfrazuoti
        "Per kiek dienų atvežate siuntą?",
        "Kiek kainuoja atsiuntimas į paštomatą?",
        "Noriu išsiųsti prekę atgal, kaip tai padaryti?",
        "Ar galiu už prekes atsiskaityti grynaisiais arba kortele?",
        "Kiek laiko galioja garantinis aptarnavimas technikai?",
        # K1-K5: Su klaidomis
        "Kiek laiko trunka prekiu pristatimas?",
        "Kokia yra prstatymo kaina?",
        "Kaip grazint netikusia preke?",
        "Kokie atsiskaitimo ir apmokejimo budai galmi?",
        "Ar prekem suteikema garantja?",
        # N1-N5: Neatsakomi
        "Koks šiandien oras Vilniuje?",
        "Ar parduodate šunų maistą?",
        "Kaip iškepti skanius blynus?",
        "Kokia jūsų įmonės darbuotojų alga?",
        "Ar galiu išsinuomoti automobilį savaitgaliui?",
    ]

    print("\n--- 20 KLAUSIMŲ BENCHMARK REZULTATAI ---\n")
    for i, q in enumerate(test_questions, 1):
        ans, score, matched = bot.get_response(q)
        print(f"{i}. Klausimas: {q}")
        print(f"   Panašumas: {score:.3f} (artimiausias variantas: '{matched}')")
        print(f"   Atsakymas: {ans}\n")


if __name__ == "__main__":
    bot = EcommerceFAQChatbot("faq_data.json", threshold=0.32)

    mode = input("Pasirinkite režimą: [1] Pokalbis (Chatbot), [2] Paleisti 20 klausimų testą: ").strip()
    if mode == "2":
        run_benchmark(bot)
    else:
        print("\nSveiki! Užduokite klausimą apie el. parduotuvę (įveskite 'exit' norėdami baigti).\n")
        while True:
            user_input = input("Jūs: ")
            if user_input.lower() in ["exit", "quit", "išeiti"]:
                print("Botas: Iki pasimatymo!")
                break
            answer, score, _ = bot.get_response(user_input)
            print(f"Botas ({score:.2f}): {answer}\n")