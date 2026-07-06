from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load model once
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def get_semantic_distractors(
        current_definition,
        all_definitions,
        top_k=3):
    current_text = current_definition["definition"]

    candidate_texts = []

    for item in all_definitions:

        if item["concept"] != current_definition["concept"]:
            candidate_texts.append(
                item["definition"]
            )

    if len(candidate_texts) <= top_k:
        return candidate_texts

    current_embedding = model.encode(
        [current_text]
    )

    candidate_embeddings = model.encode(
        candidate_texts
    )

    similarities = cosine_similarity(
        current_embedding,
        candidate_embeddings
    )[0]

    ranked_indices = np.argsort(
        similarities
    )[::-1]

    distractors = []

    for idx in ranked_indices[:top_k]:
        distractors.append(
            candidate_texts[idx]
        )

    return distractors


def get_similar_concepts(
        current_definition,
        all_definitions,
        top_k=3):

    current_text = current_definition["definition"]

    candidates = []

    for item in all_definitions:

        if item["concept"] != current_definition["concept"]:

            candidates.append(item)

    if len(candidates) <= top_k:

        return [
            item["concept"]
            for item in candidates
        ]

    current_embedding = model.encode(
        [current_text]
    )

    candidate_embeddings = model.encode(
        [
            item["definition"]
            for item in candidates
        ]
    )

    similarities = cosine_similarity(
        current_embedding,
        candidate_embeddings
    )[0]

    ranked_indices = np.argsort(
        similarities
    )[::-1]

    distractors = []

    for idx in ranked_indices[:top_k]:

        distractors.append(
            candidates[idx]["concept"]
        )

    return distractors