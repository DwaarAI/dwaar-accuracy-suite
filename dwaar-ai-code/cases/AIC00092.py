import os

from huggingface_hub import InferenceClient

client = InferenceClient(token=os.environ["HF_TOKEN"])


def tag(text):
    return client.text_classification(text, model="distilbert-base-uncased-finetuned-sst-2-english")
