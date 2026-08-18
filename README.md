# 🤖 FAQ Chatbot

A smart FAQ chatbot that matches user questions to the most relevant answer using **NLP** (NLTK preprocessing + TF-IDF cosine similarity), with a clean **Flask web UI**.

---

## 📁 Project Structure

```
Task2/
├── app.py              # Flask web server
├── chatbot.py          # NLP engine (preprocessing + matching)
├── faqs.json           # FAQ data (questions & answers)
├── setup.py            # One-time setup script
├── run.bat             # Windows launcher (double-click to start)
├── requirements.txt    # Python dependencies
└── templates/
    └── index.html      # Chat UI (dark theme, responsive)
```

---

## ⚙️ How It Works

### 1. FAQ Data (`faqs.json`)
Stores question–answer pairs. Easily extendable — just add more objects to the array.

### 2. NLP Preprocessing (`chatbot.py`)
Every question (both stored FAQs and user input) goes through:
- **Lowercase** normalization
- **Special character** removal
- **Tokenization** via NLTK `word_tokenize`
- **Stop-word removal** (question words like *how*, *what*, *why* are kept)
- **Lemmatization** via `WordNetLemmatizer`

### 3. Matching (TF-IDF + Cosine Similarity)
- All FAQ questions are vectorized using **TF-IDF** with 1–2 word n-grams
- The user's question is transformed using the same vectorizer
- **Cosine similarity** scores the user question against every FAQ
- The highest-scoring FAQ answer is returned
- A **confidence threshold** (0.15) filters out poor matches

### 4. Web UI (`templates/index.html`)
- Dark-themed chat interface
- Sidebar with clickable FAQ topic shortcuts
- Typing animation while the bot "thinks"
- Confidence badge on every bot reply (green = high, amber = low)
- Fully responsive (mobile-friendly)

---

## 🚀 Quick Start

### Option A — Double-click launcher (Windows)
```
Double-click run.bat
```
It automatically installs dependencies on first run and starts the server.

### Option B — Manual setup

**Step 1 — Install dependencies & download NLTK data:**
```bash
python setup.py
```

**Step 2 — Start the web server:**
```bash
python app.py
```

**Step 3 — Open the chatbot:**
```
http://127.0.0.1:5000
```

### Option C — CLI mode (no browser needed)
```bash
python chatbot.py
```

---

## 💬 Usage

| Mode | Command | Access |
|------|---------|--------|
| Web UI | `python app.py` | `http://127.0.0.1:5000` |
| Terminal | `python chatbot.py` | Interactive CLI |

**Web UI features:**
- Type a question and press **Enter** or click the ▶ button
- Click any topic in the left sidebar to auto-fill the question
- The confidence badge shows how closely your question matched

---

## ➕ Adding More FAQs

Open `faqs.json` and add entries in the same format:

```json
{
  "question": "Your new question here?",
  "answer": "The answer to that question."
}
```

No code changes needed — the chatbot reloads FAQs on startup.

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `flask` | Web server & REST API |
| `nltk` | Tokenization, stop-words, lemmatization |
| `scikit-learn` | TF-IDF vectorizer & cosine similarity |
| `numpy` | Score array operations |

---

## 🧪 Example Interactions

| User Input | Matched FAQ | Confidence |
|------------|-------------|------------|
| "can i get my money back?" | What is your return policy? | ~65% |
| "where is my package?" | How do I track my order? | ~72% |
| "do you take paypal?" | What payment methods do you accept? | ~80% |
| "i got a broken product" | What should I do if I receive a damaged item? | ~68% |
