def build_entity_pool(sentences, extract_entities):

    pools = {

        "PERSON": set(),
        "ORG": set(),
        "DATE": set(),
        "GPE": set()

    }

    for sentence in sentences:

        entities = extract_entities(
            sentence
        )

        for entity in entities:

            label = entity["label"]

            if label in pools:

                pools[label].add(
                    entity["text"]
                )

    return pools