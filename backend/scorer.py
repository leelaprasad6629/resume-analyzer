import re
from typing import Dict, List, Set

TECH_SKILL_CATEGORIES = {
    "languages": ["python", "java", "c#", "c++", "javascript", "typescript", "sql", "bash"],
    "frameworks": ["react", "vue", "angular", "django", "flask", "fastapi", "spring boot", "node", "express"],
    "databases": ["mysql", "postgresql", "mongodb", "redis", "sqlite"],
    "cloud": ["aws", "azure", "gcp", "docker", "kubernetes", "terraform"],
    "ai": ["tensorflow", "pytorch", "scikit-learn", "keras", "nlp", "machine learning"],
}

IMPACT_PATTERNS = [
    r"\b\d+%\b",
    r"\b\d+\+?\s+users\b",
    r"\b\d+\s+clients\b",
    r"\b\d+\s+projects\b",
    r"\bimproved\b",
    r"\bincreased\b",
    r"\breduced\b",
    r"\bdecreased\b",
    r"\bdelivered\b",
]

GRADE_BREAKPOINTS = [(90, "A+"), (80, "A"), (70, "B"), (60, "C"), (0, "D")]


def normalize_tokens(text: str) -> Set[str]:
    return {token.strip().lower() for token in re.findall(r"[a-zA-Z\+#]+", text) if token.strip()}


def keyword_score(jd_keywords: List[str], resume_text: str) -> int:
    if not jd_keywords:
        return 0
    resume_lower = resume_text.lower()
    hits = sum(1 for keyword in jd_keywords if keyword.lower() in resume_lower)
    return int(hits / len(jd_keywords) * 100)


def skills_score(resume_skills: List[str], jd_keywords: List[str]) -> int:
    resume_set = {skill.lower() for skill in resume_skills}
    jd_set = {keyword.lower() for keyword in jd_keywords}
    matches = 0
    total = 0
    for category in TECH_SKILL_CATEGORIES.values():
        for skill in category:
            total += 1
            if skill in resume_set and skill in jd_set:
                matches += 1
    if total == 0:
        return 0
    return int(matches / total * 100)


def experience_score(experience_sections: List[str]) -> int:
    if not experience_sections:
        return 20
    points = 50
    combined = " ".join(experience_sections).lower()
    if any(keyword in combined for keyword in ["intern", "internship"]):
        points += 15
    if any(keyword in combined for keyword in ["project", "built", "launched", "delivered"]):
        points += 15
    if any(keyword in combined for keyword in ["lead", "managed", "owned"]):
        points += 20
    return min(points, 100)


def education_score(education: List[str], jd_text: str) -> int:
    if not education:
        return 40
    degree_match = any(degree.lower() in jd_text.lower() for degree in education)
    base = 70 if degree_match else 60
    return min(base + len(education) * 5, 100)


def formatting_score(parsed_resume: Dict[str, object]) -> int:
    score = 0
    headings = parsed_resume.get("headings", [])
    bullet_count = parsed_resume.get("bullet_count", 0)
    if any(section in headings for section in ["experience", "education", "skills", "projects"]):
        score += 30
    if bullet_count >= 5:
        score += 30
    if parsed_resume.get("contact", {}).get("email"):
        score += 20
    if parsed_resume.get("contact", {}).get("phone"):
        score += 20
    return min(score, 100)


def impact_score(resume_text: str) -> int:
    hits = sum(bool(re.search(pattern, resume_text.lower())) for pattern in IMPACT_PATTERNS)
    return min(20 + hits * 20, 100)


def grade_from_score(score: int) -> str:
    for threshold, grade in GRADE_BREAKPOINTS:
        if score >= threshold:
            return grade
    return "D"


def calculate_section_scores(
    jd_keywords: List[str],
    resume_text: str,
    resume_skills: List[str],
    experience_sections: List[str],
    education: List[str],
    parsed_resume: Dict[str, object],
) -> Dict[str, int]:
    return {
        "formatting": formatting_score(parsed_resume),
        "keywords": keyword_score(jd_keywords, resume_text),
        "skills": skills_score(resume_skills, jd_keywords),
        "experience": experience_score(experience_sections),
        "education": education_score(education, resume_text),
        "impact": impact_score(resume_text),
    }


def calculate_ats_score(section_scores: Dict[str, int]) -> int:
    return int(
        section_scores["keywords"] * 0.40
        + section_scores["skills"] * 0.20
        + section_scores["experience"] * 0.15
        + section_scores["education"] * 0.10
        + section_scores["formatting"] * 0.10
        + section_scores["impact"] * 0.05
    )
