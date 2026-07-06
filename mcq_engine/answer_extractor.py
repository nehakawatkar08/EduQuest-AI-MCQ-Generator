import spacy

nlp = spacy.load(
    "en_core_web_sm"
)


def extract_answer(sentence):

    doc = nlp(sentence)

    entities = [

        {
            "text": ent.text,
            "label": ent.label_
        }

        for ent in doc.ents

    ]

    sentence_lower = sentence.lower()

    # Developed By

    if "developed by" in sentence_lower:

        for entity in entities:

            if entity["label"] == "PERSON":

                if entity["text"].lower() != "java":

                    return entity

    # At Organization

    if " at " in sentence_lower:

        for entity in entities:

            if entity["label"] == "ORG":

                return entity

    # Date

    for entity in entities:

        if entity["label"] == "DATE":

            return entity

    # Fallback

    if entities:

        return entities[0]

    return None