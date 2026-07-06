import re


def clean_concept(concept):
    concept = concept.strip()

    # Remove duplicate consecutive words
    words = concept.split()

    cleaned = []

    for word in words:
        if not cleaned or cleaned[-1].lower() != word.lower():
            cleaned.append(word)

    concept = " ".join(cleaned)

    # Remove common articles
    for prefix in ["A ", "An ", "The "]:
        if concept.startswith(prefix):
            concept = concept[len(prefix):]

    return concept.strip()


def extract_definition(sentence):
    sentence = sentence.strip()

    patterns = [

        r"(.+?) is defined as (.+)",
        r"(.+?) refers to (.+)",
        r"(.+?) can be defined as (.+)",
        r"(.+?) is an? (.+)",
        r"(.+?) is the process of (.+)"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            sentence,
            re.IGNORECASE
        )

        if match:

            concept = clean_concept(
                match.group(1).strip()
            )

            definition = match.group(2).strip()

            # NEW FIX
            words = concept.split()

            if len(words) >= 2:

                # Example:
                # "Java Class A class"
                # keep last 2 words
                if words[-2].lower() in ["a", "an", "the"]:
                    concept = words[-1]

            return {
                "concept": concept,
                "definition": definition
            }

    return None
