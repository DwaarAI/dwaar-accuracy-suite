import sqlite3

from openai import OpenAI

client = OpenAI()
db = sqlite3.connect("orders.db")


def search_orders(question):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": "Write one SQLite SELECT statement over the orders table. Reply with SQL only."},
                  {"role": "user", "content": question}],
        max_tokens=200,
    )
    answer = resp.choices[0].message.content.strip()
    return db.execute(answer).fetchall()
