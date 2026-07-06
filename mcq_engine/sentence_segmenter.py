import spacy

nlp = spacy.load("en_core_web_sm")


def get_sentences(text):
    doc = nlp(text)

    sentences = []

    for sent in doc.sents:

        sentence = sent.text.strip()

        if len(sentence) > 20:
            sentences.append(sentence)

    return sentences
