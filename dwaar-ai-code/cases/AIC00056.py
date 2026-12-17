from openai import OpenAI

client = OpenAI(api_key="sk-proj-GIrGYpTUhZzCaq6pmlwKQ7OgJpcgCSOp1WIIfRt5zaFfTQV1")


def embed(text):
    return client.embeddings.create(model="text-embedding-3-small", input=text).data[0].embedding
