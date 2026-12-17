import subprocess

from openai import OpenAI

client = OpenAI()
ALLOWED = {"disk": ["df", "-h"], "uptime": ["uptime"], "memory": ["free", "-m"]}


def run_ops_request(request_text):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Reply with one word: disk, uptime or memory."},
            {"role": "user", "content": request_text},
        ],
        max_tokens=200,
    )
    choice = resp.choices[0].message.content.strip().lower()
    if choice not in ALLOWED:
        raise ValueError("unsupported request")
    return subprocess.run(ALLOWED[choice], capture_output=True, text=True).stdout
