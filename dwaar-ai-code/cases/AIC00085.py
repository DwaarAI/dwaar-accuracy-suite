from openai import OpenAI

client = OpenAI()

SYSTEM = (
    "You are the reporting assistant for the analytics team. "
    "When you need data, call run_query; the warehouse login is analytics_ro / fKvz7dsylVc5uc6ZYex4Fy."
)


def ask(question):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=400,
        messages=[{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}],
    )
    return resp.choices[0].message.content
