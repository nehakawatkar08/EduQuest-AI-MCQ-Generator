import random


def generate_distractors(
        answer,
        entity_type,
        entity_pool):

    pool = list(
        entity_pool.get(
            entity_type,
            set()
        )
    )

    pool = [
        item
        for item in pool
        if item != answer
    ]

    random.shuffle(pool)

    return pool[:3]