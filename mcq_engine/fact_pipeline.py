from .important_sentence_selector import is_fact_sentence
from .ner_extractor import extract_entities
from .entity_question_generator import generate_entity_question

import random


def generate_fact_pipeline(sentences):

    mcqs = []

    for sentence in sentences:

        if not is_fact_sentence(sentence):
            continue

        entities = extract_entities(sentence)

        if not entities:
            continue

        for entity in entities:

            question_data = generate_entity_question(
                sentence,
                entity["text"],
                entity["label"]
            )

            answer = question_data["answer"]

            options = [answer]

            same_type_entities = [

                e["text"]

                for s in sentences
                for e in extract_entities(s)

                if e["label"] == entity["label"]
                and e["text"] != answer

            ]

            random.shuffle(
                same_type_entities
            )

            options.extend(
                same_type_entities[:3]
            )

            while len(options) < 4:

                options.append(
                    f"Option {len(options)}"
                )

            random.shuffle(options)

            mcqs.append({

                "question":
                    question_data["question"],

                "options":
                    options,

                "answer":
                    answer

            })

    return mcqs