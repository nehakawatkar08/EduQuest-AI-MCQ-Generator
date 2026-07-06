def clean_entity_pool(entity_pool):

    cleaned = {}

    for label, entities in entity_pool.items():

        cleaned[label] = set()

        for entity in entities:

            entity = entity.strip()

            # Skip very short values
            if len(entity) < 3:
                continue

            # Skip duplicates like:
            # "Inheritance Inheritance"

            words = entity.split()

            if (
                len(words) >= 2
                and len(set(words)) == 1
            ):
                continue

            # Skip generic terms

            bad_words = {

                "java",
                "oak",
                "bytecode",
                "cloud computing",
                "the years",
                "language java",
                "java programming",
                "the complete history"

            }

            if entity.lower() in bad_words:
                continue

            cleaned[label].add(entity)

    return cleaned