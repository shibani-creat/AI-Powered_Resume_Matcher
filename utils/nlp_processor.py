import spacy
import re
import logging

# We will try loading it, and fallback to simple regex if not downloaded to prevent crashes
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    logging.warning("spacy en_core_web_sm not found. Falling back to regex extraction.")
    nlp = None

def extract_skills(text):
    """
    Extracts potential skills from the text.
    Uses spacy NP chunks and simple keyword matching or regex as a baseline.
    """
    skills = []
    
    if nlp:
        doc = nlp(text)
        # Extract noun phrases as potential skills/keywords
        for chunk in doc.noun_chunks:
            skill = chunk.text.strip().lower()
            # Keep it concise (1-3 words) and skip single chars
            if len(skill.split()) <= 3 and len(skill) > 2:
                # remove bad chars
                skill = re.sub(r'[^a-zA-Z0-9+#\.\- ]', '', skill)
                if skill:
                    skills.append(skill)
        
        # Also extract named entities
        for ent in doc.ents:
            if ent.label_ in ['ORG', 'PRODUCT', 'GPE']:
                skills.append(ent.text.strip().lower())
    else:
        # Fallback simple extraction
        words = re.findall(r'\b[A-Za-z0-9+#\.\-]{2,}\b', text)
        skills = [w.lower() for w in words]

    # Deduplicate
    unique_skills = list(set(skills))
    return unique_skills
