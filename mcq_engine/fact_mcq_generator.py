import random

from .fact_distractor_generator import (
    generate_distractors
)


def generate_fact_mcqs(
        relation,
        entity_pool):

    mcqs = []

    subject = relation.get("subject")
    verb = relation.get("verb")

    persons = relation.get(
        "persons",
        []
    )

    organizations = relation.get(
        "organizations",
        []
    )

    dates = relation.get(
        "dates",
        []
    )

    gpes = relation.get(
        "gpes",
        []
    )

    # PERSON QUESTIONS

    if subject and persons:

        answer = persons[0]

        distractors = generate_distractors(
            answer,
            "PERSON",
            entity_pool
        )

        options = [answer] + distractors

        random.shuffle(options)

        question = (
            f"Who {verb} {subject}?"
            if verb
            else
            f"Who is associated with {subject}?"
        )

        mcqs.append({

            "question": question,
            "options": options,
            "answer": answer

        })

    # ORGANIZATION QUESTIONS

    if subject and organizations:

        answer = organizations[0]

        distractors = generate_distractors(
            answer,
            "ORG",
            entity_pool
        )

        options = [answer] + distractors

        random.shuffle(options)

        mcqs.append({

            "question":
                f"Which organization is associated with {subject}?",

            "options":
                options,

            "answer":
                answer

        })

    # YEAR QUESTIONS

    if subject and dates:

        answer = dates[0]

        distractors = generate_distractors(
            answer,
            "DATE",
            entity_pool
        )

        options = [answer] + distractors

        while len(options) < 4:

            options.append(
                str(
                    random.randint(
                        1980,
                        2025
                    )
                )
            )

        options = list(set(options))

        random.shuffle(options)

        mcqs.append({

            "question":
                f"In which year was {subject} {verb}?",

            "options":
                options[:4],

            "answer":
                answer

        })

    # LOCATION QUESTIONS

    if subject and gpes:

        answer = gpes[0]

        distractors = generate_distractors(
            answer,
            "GPE",
            entity_pool
        )

        options = [answer] + distractors

        random.shuffle(options)

        mcqs.append({

            "question":
                f"Where is {subject} associated?",

            "options":
                options,

            "answer":
                answer

        })

    return mcqs