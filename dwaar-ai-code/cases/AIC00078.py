import sqlite3

from openai import OpenAI

client = OpenAI()
db = sqlite3.connect("orders.db")


def search_orders(question):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": "Reply with the customer email mentioned in the question, nothing else."},
                  {"role": "user", "content": question}],
        max_tokens=200,
    )
    answer = resp.choices[0].message.content.strip()
    return db.execute("SELECT id, total FROM orders WHERE email = ?", (answer,)).fetchall()
