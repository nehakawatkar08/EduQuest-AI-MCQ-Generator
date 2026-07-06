import spacy

nlp = spacy.load("en_core_web_sm")

IMPORTANT_LABELS = {
    "PERSON",
    "ORG",
    "GPE",
    "LOC",
    "DATE",
    "EVENT",
    "PRODUCT"
}


def extract_entities(sentence):
    doc = nlp(sentence)

    entities = []

    for ent in doc.ents:

        if ent.label_ not in IMPORTANT_LABELS:
            continue

        text = ent.text.strip()

        # Skip very short entities
        if len(text) < 3:
            continue

        # PERSON FILTER
        if ent.label_ == "PERSON":

            words = text.split()

            # Real names are usually 2-3 words
            if len(words) < 2 or len(words) > 3:
                continue

            # Each word should start with a capital letter
            valid = True

            for word in words:

                if not word[0].isupper():
                    valid = False
                    break

            if not valid:
                continue

        # ORG FILTER
        if ent.label_ == "ORG":

            if len(text.split()) < 2:
                continue

        # DATE FILTER
        if ent.label_ == "DATE":

            if any(ch.isdigit() for ch in text):
                pass

            elif "year" in text.lower():
                continue

            elif len(text.split()) > 4:
                continue

        entities.append({
            "text": text,
            "label": ent.label_
        })

    return entities
