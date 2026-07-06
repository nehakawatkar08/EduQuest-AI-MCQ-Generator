import random

from .semantic_distractor_generator import get_similar_concepts


def build_reverse_mcq(
        current_definition,
        all_definitions):
    correct_concept = (
        current_definition["concept"]
    )

    definition = (
        current_definition["definition"]
    )

    distractors = get_similar_concepts(
        current_definition,
        all_definitions
    )

    options = (
            [correct_concept]
            + distractors
    )

    random.shuffle(options)

    correct_index = options.index(
        correct_concept
    )

    return {

        "question":

            f"Which concept is defined as:\n"
            f"'{definition}' ?",

        "options":
            options,

        "correct_index":
            correct_index
    }
