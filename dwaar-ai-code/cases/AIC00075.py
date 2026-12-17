from langchain_experimental.utilities import PythonREPL
import numexpr
from openai import OpenAI

client = OpenAI()
repl = PythonREPL()


def answer_math(question):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": "Reply with a single arithmetic expression."},
                  {"role": "user", "content": question}],
        max_tokens=100,
    )
    expression = resp.choices[0].message.content.strip()
    return repl.run("print(" + expression + ")")
