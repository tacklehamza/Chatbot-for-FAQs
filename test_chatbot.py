"""
Smoke test for FAQ Chatbot v2 — semantic model (all-MiniLM-L6-v2)
Run:  python test_chatbot.py
"""

from chatbot import FAQChatbot

bot = FAQChatbot("faqs.json")

# (question, expect_match)
tests = [
    ("How do I return an item?",                True),   # direct
    ("can i get my money back",                 True),   # paraphrase
    ("where is my package",                     True),   # informal
    ("do you take paypal",                      True),   # brand name
    ("i received a broken product",             True),   # synonym
    ("I forgot my account password",            True),   # paraphrase
    ("how do i reach customer service",         True),   # paraphrase
    ("what is the weather today",               False),  # off-topic
    ("who won the world cup",                   False),  # off-topic
    ("",                                        False),  # empty
]

DIVIDER = "=" * 60
print(f"\n{DIVIDER}")
print("  FAQ Chatbot v2 — Smoke Test  (all-MiniLM-L6-v2)")
print(DIVIDER)

passed = 0
failed = 0

for question, expect_match in tests:
    result      = bot.get_response(question)
    matched     = result["matched_q"] is not None
    correct     = matched == expect_match
    status      = "PASS" if correct else "FAIL"
    conf        = result["confidence"]
    display_q   = question if question else "(empty)"

    if correct:
        passed += 1
    else:
        failed += 1

    print(f"\n  [{status}]  Q : {display_q}")
    print(f"          A : {result['answer'][:70]}...")
    print(f"          Matched    : {result['matched_q']}")
    print(f"          Confidence : {conf:.0%}")

print(f"\n{DIVIDER}")
print(f"  Results : {passed} passed  |  {failed} failed  |  {len(tests)} total")
print(f"  Model   : {bot.model.get_sentence_embedding_dimension()}-dim embeddings  (all-MiniLM-L6-v2)")
print(f"  {'ALL TESTS PASSED ✓' if failed == 0 else 'SOME TESTS FAILED ✗'}")
print(DIVIDER + "\n")
