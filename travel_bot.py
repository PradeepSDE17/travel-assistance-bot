import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DEBUG_MODE = True


class TravelAssistanceBot:

    def __init__(self, data_path="travel_faq_production.csv"):

        print(f"\nLoading knowledge base from '{data_path}'...\n")

        self.df = pd.read_csv(data_path)

        print(f"Loaded {len(self.df)} FAQs")
        print(f"Categories: {self.df['Category'].nunique()}")
        print(f"States Covered: {self.df['State'].nunique()}")

        self.vectorizer = TfidfVectorizer(
            stop_words='english',
            lowercase=True,
            sublinear_tf=True,
            ngram_range=(1, 2)
        )

        self.tfidf_matrix = self.vectorizer.fit_transform(
            self.df["Question"]
        )

        print("\nTF-IDF Vector Space Compiled Successfully\n")

    def get_response(self, user_query, threshold = 0.40):

        if not user_query.strip():
            return "Please enter a valid travel question."

        query_vector = self.vectorizer.transform([user_query])

        similarity_scores = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        top_indices = np.argsort(similarity_scores)[-3:][::-1]

        if DEBUG_MODE:
            print("\n----- TOP MATCHES -----")

            for rank, idx in enumerate(top_indices, start=1):
                print(
                    f"{rank}. "
                    f"Score={similarity_scores[idx]:.2f} | "
                    f"{self.df.iloc[idx]['Question']}"
                )

            print("-----------------------\n")

        best_match_idx = top_indices[0]
        best_score = similarity_scores[best_match_idx]

        if best_score < threshold:
            return {
                "status": "fallback",
                "answer": (
                    "Sorry, I couldn't find a confident answer. "
                    "Try asking about destinations, itineraries, "
                    "packages, visas, hotels, or travel planning."
                ),
                "confidence": round(float(best_score), 2)
            }

        matched_row = self.df.iloc[best_match_idx]

        return {
            "status": "success",
            "answer": matched_row["Answer"],
            "matched_question": matched_row["Question"],
            "category": matched_row["Category"],
            "region": matched_row["State"],
            "confidence": round(float(best_score), 2)
        }


if __name__ == "__main__":

    bot = TravelAssistanceBot("travel_faq_production.csv")

    print("Travel Assistance Bot Ready!")
    print("Type 'exit' to quit.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Thank you for using Travel Assistance Bot!")
            break

        result = bot.get_response(user_input)

        if isinstance(result, dict):

            print(
                f"\nBot "
                f"(Confidence: {result['confidence']})"
            )

            print(f"Answer: {result['answer']}")

            if result["status"] == "success":
                print(f"Category: {result['category']}")
                print(f"Region: {result['region']}")

            print()

        else:
            print(result)