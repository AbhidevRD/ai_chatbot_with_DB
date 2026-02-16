from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import requests
from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Supabase configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    # Send to Ollama
    response = requests.post(OLLAMA_URL, json={
        "model": "opencoder:1.5b",
        "prompt": user_message,
        "stream": False
    })

    bot_reply = response.json()["response"]

    # Save to Supabase
    supabase.table("conversations").insert({
        "user_message": user_message,
        "bot_message": bot_reply
    }).execute()

    return jsonify({"response": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)
