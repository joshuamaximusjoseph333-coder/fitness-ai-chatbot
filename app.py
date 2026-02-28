import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template
from groq import Groq

load_dotenv()

app = Flask(__name__)

# 🔴 YOUR GROQ API KEY (starts with gsk_)
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(force=True)
        user_message = data.get("message")

        if not user_message:
            return jsonify({"reply": "Please type a message."})

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are a friendly fitness coach AI. Give safe, beginner-friendly advice."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        )

        reply = response.choices[0].message.content.strip()
        return jsonify({"reply": reply})

    except Exception as e:
        print("🔥 BACKEND ERROR:", e)
        return jsonify({"reply": "Server error. Check terminal."}), 500


if __name__ == "__main__":
    app.run(debug=True)

