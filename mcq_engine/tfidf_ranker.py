from sklearn.feature_extraction.text import TfidfVectorizer


def get_tfidf_scores(sentences):
    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 3)
    )

    tfidf_matrix = vectorizer.fit_transform(sentences)

    feature_names = vectorizer.get_feature_names_out()

    scores = tfidf_matrix.sum(axis=0).A1

    tfidf_scores = dict(
        zip(feature_names, scores)
    )

    return tfidf_scores
