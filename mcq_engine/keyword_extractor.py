import spacy

nlp = spacy.load("en_core_web_sm")

BAD_KEYWORDS = {
    "this chapter",
    "the chapter",
    "this system",
    "the system",
    "many applications",
    "this method",
    "these methods",
    "that method"
}


def extract_keywords(sentence):
    doc = nlp(sentence)

    keywords = []

    for chunk in doc.noun_chunks:

        keyword = chunk.text.strip().lower()

        if keyword in BAD_KEYWORDS:
            continue

        if len(keyword.split()) < 2:
            continue

        keywords.append(keyword)

    return list(set(keywords))
