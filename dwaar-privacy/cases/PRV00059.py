from openai import OpenAI

client = OpenAI()


def summarise_case(patient, ticket):
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Summarise this case: {ticket.subject}"}],
    )
    return completion.choices[0].message.content
