from huggingface_hub import InferenceClient

client = InferenceClient(token="hf_B8j1MSyvuulAtcHWdJkpYbBLhHMsnTDHom")


def tag(text):
    return client.text_classification(text, model="distilbert-base-uncased-finetuned-sst-2-english")
