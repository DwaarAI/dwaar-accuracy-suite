from pathlib import Path

import google.generativeai as genai

model = genai.GenerativeModel("gemini-1.5-pro", system_instruction="Write a Python data-cleaning script.")


def build_cleaner(schema_description):
    response = model.generate_content(schema_description)
    code = response.text
    Path("generated/cleaner.py").write_text(code)
    return Path("generated/cleaner.py")
