import spacy

nlp = spacy.load("en_core_web_sm")


def analyze_sentence(sentence):
    doc = nlp(sentence)

    for token in doc:
        print(
            token.text,
            token.dep_,
            token.head.text
        )
