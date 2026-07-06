def generate_entity_question(
        sentence,
        entity_text,
        entity_label):

    if entity_label == "PERSON":

        question = sentence.replace(
            entity_text,
            "Who"
        )

    elif entity_label == "DATE":

        question = sentence.replace(
            entity_text,
            "which year"
        )

    elif entity_label in ["GPE", "LOC"]:

        question = sentence.replace(
            entity_text,
            "which place"
        )

    elif entity_label == "ORG":

        question = sentence.replace(
            entity_text,
            "which organization"
        )

    else:

        question = sentence.replace(
            entity_text,
            "What"
        )

    question = question.strip()

    if question.endswith("."):
        question = question[:-1]

    if not question.endswith("?"):
        question += "?"

    return {
        "question": question,
        "answer": entity_text
    }