"""
setup.py — One-time setup script for FAQ Chatbot v2 (Semantic Model)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Downloads:
  • Python packages  (flask, spacy, sentence-transformers, torch …)
  • SpaCy model      (en_core_web_sm  ~12 MB)
  • Sentence-transformer model  (all-MiniLM-L6-v2  ~80 MB, auto-cached)

Run once:
    python setup.py
"""

import subprocess
import sys
import os

DIVIDER = "=" * 55

def step(n, title):
    print(f"\n{DIVIDER}")
    print(f"  Step {n}: {title}")
    print(DIVIDER)

# ── Step 1: pip packages ──────────────────────────────────────────────
step(1, "Installing Python packages ...")
subprocess.check_call([
    sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
])
print("\n✔  Packages installed.")

# ── Step 2: SpaCy model ───────────────────────────────────────────────
step(2, "Downloading SpaCy model (en_core_web_sm) ...")
try:
    import spacy
    spacy.load("en_core_web_sm")
    print("  ✔  en_core_web_sm already present.")
except OSError:
    print("  ↓  Downloading ...")
    subprocess.check_call([
        sys.executable, "-m", "spacy", "download", "en_core_web_sm"
    ])
    print("  ✔  en_core_web_sm downloaded.")

# ── Step 3: sentence-transformer model ───────────────────────────────
step(3, "Downloading sentence-transformer model (all-MiniLM-L6-v2) ...")
print("  (this is ~80 MB, cached after first download)")
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
print("  ✔  Model loaded and cached.")

# ── Step 4: Verify chatbot ────────────────────────────────────────────
step(4, "Verifying chatbot end-to-end ...")
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from chatbot import FAQChatbot

bot = FAQChatbot("faqs.json")
tests = [
    ("How do I return an item?",  True),
    ("can I get my money back",   True),
    ("where is my package",       True),
    ("what is the weather today", False),
]

all_ok = True
for q, expect in tests:
    r = bot.get_response(q)
    matched = r["matched_q"] is not None
    ok = matched == expect
    if not ok:
        all_ok = False
    icon = "✔" if ok else "✗"
    print(f"  {icon}  [{r['confidence']:.0%}]  {q}")

# ── Done ──────────────────────────────────────────────────────────────
print(f"\n{DIVIDER}")
if all_ok:
    print("  ✅  Setup complete — all checks passed!")
else:
    print("  ⚠️  Setup done but some checks failed. Check output above.")
print()
print("  To start the web app:   python app.py")
print("  Then open:              http://127.0.0.1:5000")
print()
print("  To use CLI mode:        python chatbot.py")
print(DIVIDER + "\n")
