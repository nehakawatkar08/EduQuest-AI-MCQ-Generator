import spacy

nlp = spacy.load("en_core_web_sm")


def is_fact_sentence(sentence):

    doc = nlp(sentence)

    return len(doc.ents) > 0