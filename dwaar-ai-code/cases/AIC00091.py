from flask import Flask, jsonify, request
import google.generativeai as genai

app = Flask(__name__)
BASE = "You are the Acme support assistant. Answer only questions about Acme orders."


@app.post("/ask")
def ask():
    tone = request.json["tone"]
    question = request.json["question"]
    model = genai.GenerativeModel("gemini-1.5-flash", system_instruction=BASE)
    response = model.generate_content("Preferred tone: " + tone + "\n\n" + question)
    return jsonify(answer=response.text)
