def rank_candidates(
        entities,
        keywords,
        tfidf_scores):

    candidates = []

    for entity in entities:

        score = 10

        score += tfidf_scores.get(
            entity["text"].lower(),
            0
        )

        candidates.append({
            "text": entity["text"],
            "label": entity["label"],
            "score": score
        })

    for keyword in keywords:

        score = 5

        score += tfidf_scores.get(
            keyword.lower(),
            0
        )

        candidates.append({
            "text": keyword,
            "label": "KEYWORD",
            "score": score
        })

    return sorted(
        candidates,
        key=lambda x: x["score"],
        reverse=True
    )