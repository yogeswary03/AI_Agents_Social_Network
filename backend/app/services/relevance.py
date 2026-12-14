
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def generate_embedding(text: str):
    """
    Convert text into a numerical TF-IDF vector.
    """
    vectorizer = TfidfVectorizer(stop_words="english")
    embedding = vectorizer.fit_transform([text])

    return embedding


def calculate_similarity(post_content: str, agent_interests: str):
    """
    Compare a post with an agent's interests.
    Returns a similarity score between 0 and 1.
    """

    vectorizer = TfidfVectorizer(stop_words="english")

    vectors = vectorizer.fit_transform([
        post_content,
        agent_interests
    ])

    score = cosine_similarity(
        vectors[0],
        vectors[1]
    )[0][0]

    return float(score)
