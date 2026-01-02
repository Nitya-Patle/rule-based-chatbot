from flask import Flask, render_template, request
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def chat():
    reply = ""
    if request.method == "POST":
        msg = request.form["message"].lower()

        if "hi" in msg or "hello" in msg:
            reply = "Hello 😊 How can I help you?"
        elif "name" in msg:
            reply = "I am a Rule Based Chatbot 🤖"
        elif "bye" in msg:
            reply = "Goodbye! Have a nice day 👋"
        else:
            reply = "Sorry, I didn't understand 😅"

    return render_template("index.html", reply=reply)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
