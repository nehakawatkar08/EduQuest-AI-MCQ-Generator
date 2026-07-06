import spacy

nlp = spacy.load("en_core_web_sm")


def extract_relations(sentence):

    doc = nlp(sentence)

    relation = {
        "subject": None,
        "verb": None,
        "persons": [],
        "organizations": [],
        "dates": [],
        "gpes": []
    }

    # entities

    for ent in doc.ents:

        if ent.label_ == "PERSON":
            relation["persons"].append(ent.text)

        elif ent.label_ == "ORG":
            relation["organizations"].append(ent.text)

        elif ent.label_ == "DATE":
            relation["dates"].append(ent.text)

        elif ent.label_ == "GPE":
            relation["gpes"].append(ent.text)

    # subject + verb

    for token in doc:

        if token.dep_ in ["nsubj", "nsubjpass"]:

            subtree = list(token.subtree)

            relation["subject"] = " ".join(
                t.text for t in subtree
            )

        if token.dep_ == "ROOT":

            relation["verb"] = token.lemma_

    return relation