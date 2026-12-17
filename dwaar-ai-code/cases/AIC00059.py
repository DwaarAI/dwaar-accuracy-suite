from flask import Flask, jsonify, request
import google.generativeai as genai

app = Flask(__name__)
BASE = "You are the Acme support assistant. Answer only questions about Acme orders."


@app.post("/ask")
def ask():
    tone = request.json["tone"]
    question = request.json["question"]
    model = genai.GenerativeModel("gemini-1.5-flash", system_instruction=BASE + " Use this tone: " + tone)
    response = model.generate_content(question)
    return jsonify(answer=response.text)
