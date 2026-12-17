import subprocess

from openai import OpenAI

client = OpenAI()


def run_ops_request(request_text):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Translate the request into one bash command. Reply with the command only."},
            {"role": "user", "content": request_text},
        ],
        max_tokens=200,
    )
    command = resp.choices[0].message.content.strip()
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout
