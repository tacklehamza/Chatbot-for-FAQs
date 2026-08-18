"""
FAQ Chatbot - Core NLP engine  (v2 — Semantic Model)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
NLP Pipeline:
  • SpaCy  (en_core_web_sm)  — tokenisation, lemmatisation, stop-word removal
  • sentence-transformers    — all-MiniLM-L6-v2 (384-dim sentence embeddings)
  • Cosine similarity        — semantic matching (understands meaning, not just words)

Upgrade over v1 (TF-IDF):
  • "money back" correctly matches "return policy"  without a synonym map
  • "broken product" matches "damaged item" automatically
  • "paypal" matches "payment methods" by meaning
  • Off-topic queries score near 0 reliably
"""

import json
import os
import numpy as np

# ── SpaCy ─────────────────────────────────────────────────────────────────────
import spacy

def load_spacy_model():
    """Load en_core_web_sm, auto-downloading if absent."""
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        print("  ↓  Downloading SpaCy model en_core_web_sm ...")
        os.system("python -m spacy download en_core_web_sm")
        return spacy.load("en_core_web_sm")

nlp = load_spacy_model()

# ── Sentence Transformers ──────────────────────────────────────────────────────
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Model is downloaded once and cached by the library (~80 MB)
_MODEL_NAME = "all-MiniLM-L6-v2"


# ─────────────────────────────────────────────
#  Text Preprocessing  (SpaCy)
# ─────────────────────────────────────────────

def preprocess(text: str) -> str:
    """
    SpaCy-based preprocessing:
      1. Lowercase & parse
      2. Remove stop-words and punctuation
      3. Lemmatise each token
    Returns a clean string used for display / fallback only.
    The semantic model operates on the raw cleaned text directly.
    """
    doc = nlp(text.lower())
    tokens = [
        token.lemma_
        for token in doc
        if not token.is_stop and not token.is_punct and token.lemma_.strip()
    ]
    return " ".join(tokens)


# ─────────────────────────────────────────────
#  FAQ Chatbot Class  (Semantic)
# ─────────────────────────────────────────────

class FAQChatbot:
    """
    Semantic FAQ chatbot using sentence-transformers.

    All FAQ questions are encoded at startup into 384-dim embeddings.
    User queries are encoded on the fly and matched via cosine similarity.
    """

    # Cosine similarity threshold  (range 0–1)
    # all-MiniLM scores typically:  >0.55 = good match, <0.30 = off-topic
    CONFIDENCE_THRESHOLD = 0.30

    def __init__(self, faq_path: str = "faqs.json"):
        print("  Loading sentence-transformer model ...")
        self.model = SentenceTransformer(_MODEL_NAME)

        self.faqs      = self._load_faqs(faq_path)
        self.questions = [faq["question"] for faq in self.faqs]
        self.answers   = [faq["answer"]   for faq in self.faqs]

        print("  Encoding FAQ questions ...")
        # Encode FAQ questions as semantic vectors (done once at startup)
        self.faq_embeddings = self.model.encode(
            self.questions,
            convert_to_numpy=True,
            show_progress_bar=False,
        )
        print("  ✔  Chatbot ready.\n")

    # ------------------------------------------------------------------
    def _load_faqs(self, path: str):
        with open(path, "r", encoding="utf-8") as f:
            faqs = json.load(f)
        if not faqs:
            raise ValueError("FAQ file is empty.")
        return faqs

    # ------------------------------------------------------------------
    def get_response(self, user_input: str) -> dict:
        """
        Semantically match *user_input* against stored FAQs.

        Returns a dict:
          answer      — best matching answer (or polite fallback)
          matched_q   — the FAQ question that was matched
          confidence  — cosine similarity score (0–1)
          top_matches — list of top-3 matches with scores
          model       — model name used
        """
        if not user_input.strip():
            return {
                "answer":      "Please type a question and I'll do my best to help!",
                "matched_q":   None,
                "confidence":  0.0,
                "top_matches": [],
                "model":       _MODEL_NAME,
            }

        # Encode user query
        query_embedding = self.model.encode(
            [user_input],
            convert_to_numpy=True,
            show_progress_bar=False,
        )

        # Cosine similarity against all FAQ embeddings
        scores = cosine_similarity(query_embedding, self.faq_embeddings).flatten()

        # Top-3 matches
        top_indices = np.argsort(scores)[::-1][:3]
        top_matches = [
            {
                "question": self.questions[i],
                "score":    round(float(scores[i]), 4),
            }
            for i in top_indices
        ]

        best_idx   = int(np.argmax(scores))
        best_score = float(scores[best_idx])

        if best_score < self.CONFIDENCE_THRESHOLD:
            return {
                "answer": (
                    "I'm sorry, I couldn't find a good match for your question. "
                    "Please try rephrasing, or contact our support team for help."
                ),
                "matched_q":   None,
                "confidence":  round(best_score, 4),
                "top_matches": top_matches,
                "model":       _MODEL_NAME,
            }

        return {
            "answer":      self.answers[best_idx],
            "matched_q":   self.questions[best_idx],
            "confidence":  round(best_score, 4),
            "top_matches": top_matches,
            "model":       _MODEL_NAME,
        }

    # ------------------------------------------------------------------
    def list_topics(self) -> list:
        """Return all FAQ questions (for sidebar display in UI)."""
        return self.questions


# ─────────────────────────────────────────────
#  CLI mode  (run directly)
# ─────────────────────────────────────────────

if __name__ == "__main__":
    bot = FAQChatbot()
    print(f"FAQ Chatbot ready  [model: {_MODEL_NAME}]")
    print("Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit", "bye"):
            print("Bot: Goodbye!")
            break
        result = bot.get_response(user_input)
        print(f"Bot: {result['answer']}")
        if result["matched_q"]:
            print(
                f"     [Matched: \"{result['matched_q']}\" "
                f"| Confidence: {result['confidence']:.0%}]\n"
            )
        else:
            print()
