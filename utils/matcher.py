import faiss
from sentence_transformers import SentenceTransformer
import numpy as np
import re

# Load pre-trained model (downloads on first run)
model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_keywords(text):
    words = re.findall(r'\b[A-Za-z0-9+#\.\-]{2,}\b', text)
    return set([w.lower() for w in words])

def match_skills(resume_skills, job_description):
    """
    Match candidate skills with job description using SentenceTransformers + FAISS
    Returns: match_score, matched_skills, missing_skills
    """
    jd_keywords = extract_keywords(job_description)
    resume_skills_set = set(resume_skills)
    
    if not resume_skills:
        return 0, [], list(jd_keywords)[:10]

    # 1. Vector DB (FAISS) based semantic matching
    # Embed the JD and the Resume Skills
    jd_embedding = model.encode([job_description])
    
    combined_skills_text = " ".join(resume_skills)
    combined_embedding = model.encode([combined_skills_text])
    
    # Cosine Similarity to get a percentage score
    jd_emb = jd_embedding[0]
    sk_emb = combined_embedding[0]
    sim = np.dot(jd_emb, sk_emb) / (np.linalg.norm(jd_emb) * np.linalg.norm(sk_emb))
    score = round(float(sim) * 100, 2)
    # Ensure score is between 0 and 100, sometimes it might go slightly over or under due to float precision
    score = max(0, min(100, score))
    
    # 2. Heuristics for matched/missing
    matched = list(resume_skills_set.intersection(jd_keywords))
    missing = list(jd_keywords - resume_skills_set)
    
    # Filter out very common stop words if any leaked, and keep the most relevant missing ones
    # For now, just taking a subset to avoid overwhelming the UI
    missing = [m for m in missing if len(m) > 3]
    missing = sorted(missing, key=len, reverse=True)[:15]
    
    return score, matched, missing
