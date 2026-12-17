from flask import Flask, jsonify, request
from openai import OpenAI

client = OpenAI()

app = Flask(__name__)
BASE = "You are the Acme support assistant. Answer only questions about Acme orders."


@app.post("/ask")
def ask():
    tone = request.json["tone"]
    question = request.json["question"]
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=400,
        messages=[
            {"role": "system", "content": BASE},
            {"role": "user", "content": "Preferred tone: " + tone + "\n\n" + question},
        ],
    )
    return jsonify(answer=resp.choices[0].message.content)
