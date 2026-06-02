import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

resume_text = """
Paste your resume text here
"""

job_description = """
Paste job description here
"""

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

resume_cleaned = clean_text(resume_text)
job_cleaned = clean_text(job_description)

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform([resume_cleaned, job_cleaned])

similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
score = round(similarity[0][0] * 100, 2)

print(f"Match Score: {score}%")

if score >= 70:
    print("Strong match — your resume aligns well with this job")
elif score >= 50:
    print("Moderate match — consider adding more relevant keywords")
elif score >= 30:
    print("Weak match — your resume may need significant tailoring")
else:
    print("Poor match — this role may not align with your current experience")

job_words = set(job_cleaned.split())
resume_words = set(resume_cleaned.split())

matched_keywords = job_words.intersection(resume_words)
missing_keywords = job_words.difference(resume_words)

print(f"\nMatched keywords ({len(matched_keywords)}):")
print(matched_keywords)

print(f"\nMissing keywords ({len(missing_keywords)}):")
print(missing_keywords)
