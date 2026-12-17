import json

import anthropic

client = anthropic.Anthropic()


def extract_settings(ticket_text):
    msg = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=512,
        system="Extract the deployment settings from the ticket as a JSON object.",
        messages=[{"role": "user", "content": ticket_text}],
    )
    return json.loads(msg.content[0].text)
