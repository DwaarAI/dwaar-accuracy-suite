from openai import OpenAI

client = OpenAI()


def summarise_case(patient, ticket):
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Summarise this case: {patient.medical_history}"}],
    )
    return completion.choices[0].message.content
