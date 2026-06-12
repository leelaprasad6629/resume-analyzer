from backend.database import save_report
from backend.keyword_extractor import extract_keywords
from backend.parser import parse_resume_file, parse_text_file
from backend.scorer import (
    calculate_ats_score,
    calculate_section_scores,
    grade_from_score,
)


def build_risks(section_scores, missing_keywords, resume_text):
    risks = []
    if section_scores["keywords"] < 70 and missing_keywords:
        for keyword in missing_keywords[:3]:
            risks.append({"title": f"Missing {keyword} keyword", "severity": "High"})
    if section_scores["formatting"] < 60:
        risks.append({"title": "Weak ATS-friendly formatting", "severity": "Medium"})
    if section_scores["impact"] < 50:
        risks.append({"title": "Missing measurable achievements", "severity": "Medium"})
    if section_scores["skills"] < 50:
        risks.append({"title": "Limited technical skill alignment", "severity": "Low"})
    return risks[:5]


def build_recommendations(section_scores, missing_keywords):
    recommendations = []
    if missing_keywords:
        recommendations.append("Add missing keywords from the job description.")
    if section_scores["formatting"] < 70:
        recommendations.append("Use clear ATS-friendly headings and bullet points.")
    if section_scores["impact"] < 60:
        recommendations.append("Add measurable results, such as percentages and user counts.")
    if section_scores["skills"] < 60:
        recommendations.append("Highlight more technical tools and frameworks relevant to the JD.")
    if not recommendations:
        recommendations.append("Your resume is well-aligned. Keep refining descriptions and impact.")
    return recommendations


def build_summary(section_scores, resume_text):
    strong = []
    if section_scores["keywords"] > 80:
        strong.append("strong keyword match")
    if section_scores["skills"] > 75:
        strong.append("good technical skills coverage")
    if section_scores["education"] > 80:
        strong.append("solid education alignment")
    if not strong:
        return "Resume has room to improve keyword targeting, technical sections, and impact descriptions."
    return "Resume shows " + ", ".join(strong) + ", with targeted improvement opportunities." 


def analyze_resume(resume_bytes: bytes, filename: str, jd_text: str):
    resume_text = parse_text_file(resume_bytes, filename)
    jd_text_norm = jd_text.strip()

    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text_norm)

    parsed_resume = parse_resume_file(resume_bytes, filename)
    section_scores = calculate_section_scores(
        jd_keywords,
        resume_text,
        parsed_resume["skills"],
        parsed_resume["experience"],
        parsed_resume["education"],
        parsed_resume,
    )

    ats_score = calculate_ats_score(section_scores)
    grade = grade_from_score(ats_score)

    strong_keywords = [kw for kw in jd_keywords if kw.lower() in resume_text.lower()][:20]
    missing_keywords = [kw for kw in jd_keywords if kw.lower() not in resume_text.lower()][:20]

    report = {
        "ats_score": ats_score,
        "grade": grade,
        "summary": build_summary(section_scores, resume_text),
        "section_scores": section_scores,
        "missing_keywords": missing_keywords,
        "strong_keywords": strong_keywords,
        "risks": build_risks(section_scores, missing_keywords, resume_text),
        "recommendations": build_recommendations(section_scores, missing_keywords),
        "resume_extract": parsed_resume,
    }

    try:
        save_report(filename, jd_text, report)
    except Exception:
        pass

    return report
