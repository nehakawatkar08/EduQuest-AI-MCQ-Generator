import re


def clean_text(text):
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove standalone page numbers
    text = re.sub(r'\b\d+\b', '', text)

    # Remove multiple spaces again
    text = re.sub(r'\s+', ' ', text)

    return text.strip()
