from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(job_desc, resumes):

    documents = [job_desc] + resumes

    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(documents)

    scores = cosine_similarity(tfidf[0:1], tfidf[1:]).flatten()

    ranked = list(enumerate(scores))
    ranked = sorted(ranked, key=lambda x: x[1], reverse=True)

    return ranked