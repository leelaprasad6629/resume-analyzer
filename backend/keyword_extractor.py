import re
from typing import List

from sklearn.feature_extraction.text import TfidfVectorizer

TECH_SKILLS = [
    "Python", "Java", "C#", "C++", "SQL", "NoSQL", "PostgreSQL", "MySQL", "MongoDB",
    "Docker", "Kubernetes", "AWS", "Azure", "GCP", "FastAPI", "Flask", "Django",
    "Pandas", "NumPy", "scikit-learn", "TensorFlow", "PyTorch", "Power BI", "Tableau",
    "JavaScript", "TypeScript", "React", "Vue", "Angular", "HTML", "CSS", "Git",
    "REST", "GraphQL", "Linux", "CI/CD", "Jenkins", "Spark", "Hadoop", "NLP", "Machine Learning"
]


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def extract_keywords(text: str, top_n: int = 30) -> List[str]:
    cleaned = normalize_text(text)
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=top_n)
    try:
        tfidf = vectorizer.fit_transform([cleaned])
    except ValueError:
        return []

    candidate_keywords = vectorizer.get_feature_names_out()
    selected = []
    for keyword in candidate_keywords:
        if len(keyword) > 1:
            selected.append(keyword.title())
    for skill in TECH_SKILLS:
        if skill.lower() in cleaned and skill.title() not in selected:
            selected.append(skill.title())
    return selected[:top_n]
