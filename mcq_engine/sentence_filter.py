def is_valid_sentence(sentence):

    words = sentence.split()

    # Too short
    if len(words) < 5:
        return False

    # Too long
    if len(words) > 50:
        return False

    # Must contain a verb
    verbs = [
        "is", "are", "was", "were",
        "has", "have", "had",
        "contains", "contain",
        "developed", "created",
        "uses", "supports",
        "provides", "includes"
    ]

    sentence_lower = sentence.lower()

    if not any(v in sentence_lower for v in verbs):
        return False

    return True