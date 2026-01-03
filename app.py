from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_msg = data.get("message", "").lower()

    if user_msg == "":
        reply = "Please type something 🙂"
    elif "hello" in user_msg or "hi" in user_msg:
        reply = "Hello 👋 How can I help you?"
    elif "how are you" in user_msg:
        reply = "I'm doing great 😊 Thanks for asking!"
    elif "name" in user_msg:
        reply = "I am a Rule-Based Chatbot 🤖"
    elif "bye" in user_msg:
        reply = "Goodbye 👋 Have a nice day!"
    else:
        reply = "Sorry 😅 I didn't understand that."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
