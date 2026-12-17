from flask import Flask, jsonify, request
import anthropic

client = anthropic.Anthropic()

app = Flask(__name__)
BASE = "You are the Acme support assistant. Answer only questions about Acme orders."


@app.post("/ask")
def ask():
    tone = request.json["tone"]
    question = request.json["question"]
    msg = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=400,
        system=BASE,
        messages=[{"role": "user", "content": "Preferred tone: " + tone + "\n\n" + question}],
    )
    return jsonify(answer=msg.content[0].text)
