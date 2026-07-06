import random

from .semantic_distractor_generator import (
    get_semantic_distractors
)


def build_mcq_v2(
        current_definition,
        all_definitions):
    concept = current_definition["concept"]

    correct_answer = (
        current_definition["definition"]
    )

    distractors = get_semantic_distractors(
        current_definition,
        all_definitions,
        top_k=3
    )

    options = (
            [correct_answer] +
            distractors
    )

    random.shuffle(options)

    correct_index = (
        options.index(correct_answer)
    )

    return {
        "question":
            f"What is {concept}?",

        "options":
            options,

        "correct_index":
            correct_index
    }
