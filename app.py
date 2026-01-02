from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Rule-based chatbot logic
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hi" in user_input or "hello" in user_input:
        return "Hello! 😊 How can I help you?"

    elif "your name" in user_input:
        return "I am a Rule-Based Chatbot created for an internship project."

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"

    elif "help" in user_input:
        return "Sure! Please tell me what you need help with."

    elif "bye" in user_input:
        return "Goodbye! Have a nice day 👋"

    elif "thank" in user_input:
        return "You're welcome! 😊"

    else:
        return "Sorry, I didn't understand that. Can you rephrase?"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_msg = request.json["message"]
    return jsonify({"reply": chatbot_response(user_msg)})

if __name__ == "__main__":
    app.run(debug=True)
