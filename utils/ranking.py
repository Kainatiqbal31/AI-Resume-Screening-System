from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def text_similarity(job_desc, resumes):
    """TF-IDF cosine similarity of each resume to the job description (0..1)."""
    vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
    tfidf = vec.fit_transform([job_desc] + resumes)
    return cosine_similarity(tfidf[0:1], tfidf[1:]).flatten()


def score_candidates(job_desc, job_skills, candidates):
    """Blend skill coverage (60%) with text similarity (40%) and rank candidates."""
    sims = text_similarity(job_desc, [c["text"] for c in candidates])
    for c, sim in zip(candidates, sims):
        have = set(c["skills"])
        sim = float(sim)
        c["matched"] = [s for s in job_skills if s in have]
        c["missing"] = [s for s in job_skills if s not in have]
        c["extra"] = [s for s in c["skills"] if s not in job_skills][:8]
        coverage = len(c["matched"]) / len(job_skills) if job_skills else sim
        c["coverage"] = round(coverage * 100)
        c["similarity"] = round(sim * 100)
        c["score"] = round((0.6 * coverage + 0.4 * min(1.0, sim * 2)) * 100)
        if c["score"] >= 70:
            c["verdict"] = "Strong match"
        elif c["score"] >= 45:
            c["verdict"] = "Possible fit"
        else:
            c["verdict"] = "Weak match"
    return sorted(candidates, key=lambda c: c["score"], reverse=True)
