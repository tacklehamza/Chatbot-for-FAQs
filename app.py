"""
Flask web server for the FAQ Chatbot UI.
"""

from flask import Flask, render_template, request, jsonify
from chatbot import FAQChatbot

app = Flask(__name__)
bot = FAQChatbot("faqs.json")


@app.route("/")
def index():
    topics = bot.list_topics()
    return render_template("index.html", topics=topics)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    result = bot.get_response(user_message)
    return jsonify(result)


if __name__ == "__main__":
    print("Starting FAQ Chatbot server at http://127.0.0.1:5000")
    app.run(debug=True)
