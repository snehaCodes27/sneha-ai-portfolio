from flask import Flask, request, jsonify, render_template
from ml.chatbot_model import get_response
import os


app = Flask(__name__)
app.config.from_pyfile("instance/config.py")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_text = request.json["message"]
    reply = get_response(user_text)
    return jsonify({"reply": reply})



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)