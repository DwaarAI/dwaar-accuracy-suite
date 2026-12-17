from flask import Flask, jsonify, request
from mistralai import Mistral

app = Flask(__name__)
client = Mistral()
RULES = "You translate product descriptions. Never output prices."


@app.post("/translate")
def translate():
    glossary = request.form.get("glossary", "")
    text = request.form.get("text", "")
    resp = client.chat.complete(
        model="mistral-large-latest",
        messages=[
            {"role": "system", "content": RULES},
            {"role": "user", "content": "Glossary: " + glossary + "\n\n" + text},
        ],
    )
    return jsonify(text=resp.choices[0].message.content)
