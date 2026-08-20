# FAQ Chatbot

A smart, NLP-powered FAQ chatbot that understands user questions and returns the most relevant answers using **NLTK, TF-IDF, and Cosine Similarity**.

The project includes a clean, responsive **Flask web interface** as well as a command-line mode, making it a practical example of applying Natural Language Processing to a real-world question-answering problem.

---

## Features

* NLP-based question processing
* Text normalization and tokenization
* Stop-word removal and lemmatization
* TF-IDF vectorization
* Cosine similarity-based answer matching
* Confidence threshold for weak matches
* Interactive Flask web interface
* Responsive and mobile-friendly UI
* Real-time chatbot responses
* Easily expandable FAQ database
* Command-line interface
* Included chatbot tests

---
## 📸 Screenshots

### Chatbot Interface

![FAQ Chatbot Interface](home-page.png)

### Chatbot Conversation

![FAQ Chatbot Conversation](chatbot-conversation.png)
![FAQ Chatbot Conversation](chatbot-conversation2.png)

## How It Works

The chatbot follows a simple NLP pipeline:

```text
User Question
      ↓
Text Preprocessing
      ↓
Tokenization & Lemmatization
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
Best FAQ Match
      ↓
Confidence Check
      ↓
Generated Answer
```

### 1. FAQ Dataset

FAQ questions and answers are stored in:

```text
faqs.json
```

New questions can be added without modifying the core chatbot logic.

### 2. NLP Preprocessing

User questions and stored FAQs are processed using:

* Lowercase normalization
* Special-character removal
* Tokenization
* Stop-word removal
* Lemmatization using NLTK

### 3. TF-IDF

The processed FAQ questions are converted into numerical vectors using **TF-IDF (Term Frequency–Inverse Document Frequency)**.

### 4. Cosine Similarity

The chatbot compares the user's question with all available FAQ questions and calculates similarity scores.

The FAQ with the highest similarity score is selected as the potential answer.

### 5. Confidence Threshold

A minimum confidence threshold is used to prevent the chatbot from returning unreliable matches.

---

## User Interface

The web application provides:

* Clean dark-themed interface
* Interactive chat experience
* FAQ topic shortcuts
* Typing animation
* Confidence indicators
* Responsive design for different screen sizes

---

## Tech Stack

| Technology          | Purpose                          |
| ------------------- | -------------------------------- |
| Python              | Core programming language        |
| Flask               | Web application framework        |
| NLTK                | Natural Language Processing      |
| Scikit-learn        | TF-IDF & similarity calculations |
| NumPy               | Numerical operations             |
| HTML/CSS/JavaScript | Frontend interface               |

---

## 📁 Project Structure

```text
Chatbot-for-FAQs/
│
├── app.py
├── chatbot.py
├── faqs.json
├── requirements.txt
├── setup.py
├── run.bat
├── test_chatbot.py
│
└── templates/
    └── index.html
```

---

## Getting Started

### Prerequisites

Make sure you have:

* Python 3.x
* Git

installed on your system.

### 1. Clone the Repository

```bash
git clone https://github.com/tacklehamza/Chatbot-for-FAQs.git
```

```bash
cd Chatbot-for-FAQs
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Download Required NLTK Data

Run:

```bash
python setup.py
```

### 4. Start the Application

```bash
python app.py
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

---

## Command-Line Mode

The chatbot can also be used directly from the terminal:

```bash
python chatbot.py
```

---

## Adding New FAQs

Open:

```text
faqs.json
```

and add a new question-answer pair:

```json
{
    "question": "Your new question?",
    "answer": "Your answer."
}
```

No changes to the core chatbot logic are required.

---

## Testing

Run the available chatbot tests with:

```bash
python test_chatbot.py
```

---

## Learning Objectives

This project demonstrates practical implementation of:

* Natural Language Processing
* Text preprocessing
* Feature extraction
* TF-IDF
* Cosine similarity
* Information retrieval
* Flask web development
* Basic AI chatbot architecture
* Connecting NLP logic with a web interface

---

## Future Improvements

Possible improvements include:

* Transformer-based NLP models
* Sentence embeddings
* Semantic search
* Database-backed FAQ management
* Multi-language support
* User authentication
* Chat analytics
* Cloud deployment
* Voice-based interaction

---

## Author

**Muhammad Hamza Zahid**

Computer Science Student | Aspiring AI Engineer

GitHub:
https://github.com/tacklehamza

---

## License

This project is available for educational and learning purposes.
