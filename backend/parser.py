import io
import re
from typing import Dict, List

import fitz
import pdfplumber
from docx import Document

SKILL_KEYWORDS = [
    "python", "java", "c#", "c++", "sql", "nosql", "postgresql", "mysql", "mongodb",
    "docker", "kubernetes", "aws", "azure", "gcp", "fastapi", "flask", "django",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "power bi", "tableau",
    "javascript", "typescript", "react", "vue", "angular", "html", "css", "git",
    "rest", "graphql", "linux", "ci/cd", "jenkins", "azure devops", "spark", "hadoop",
    "machine learning", "nlp", "computer vision", "data science", "microservices"
]

DEGREE_KEYWORDS = [
    "bachelor", "master", "b.sc", "b.s.", "beng", "m.sc", "m.s.", "mba", "phd", "doctorate"
]

PROJECT_KEYWORDS = ["project", "application", "platform", "solution", "tool", "website", "system"]

CERTIFICATION_KEYWORDS = ["certified", "certificate", "certification", "aws", "azure", "google cloud", "pmp"]

CONTACT_PATTERNS = {
    "email": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    "phone": r"(?:\+\d{1,3}[-.\s]?)?(?:\(\d{2,4}\)|\d{2,4})[-.\s]?\d{3,4}[-.\s]?\d{3,4}",
}

HEADING_PATTERNS = ["experience", "education", "skills", "projects", "certifications", "summary", "contact"]


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip()).lower()


def parse_pdf_text(pdf_bytes: bytes) -> str:
    text = []
    with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
        for page in doc:
            text.append(page.get_text())
    return "\n".join(text).strip()


def parse_docx_text(docx_bytes: bytes) -> str:
    document = Document(io.BytesIO(docx_bytes))
    paragraphs = [p.text for p in document.paragraphs if p.text]
    return "\n".join(paragraphs).strip()


def parse_text_file(file_bytes: bytes, filename: str) -> str:
    if filename.lower().endswith(".pdf"):
        return parse_pdf_text(file_bytes)
    if filename.lower().endswith(".docx"):
        return parse_docx_text(file_bytes)
    return file_bytes.decode("utf-8", errors="ignore")


def extract_contact_info(text: str) -> Dict[str, List[str]]:
    result = {"email": [], "phone": []}
    for key, pattern in CONTACT_PATTERNS.items():
        result[key] = re.findall(pattern, text)
    return result


def extract_section_lines(text: str, section_names: List[str]) -> List[str]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    output = []
    capture = False
    for line in lines:
        lower = line.lower()
        if any(name in lower for name in section_names):
            capture = True
            continue
        if capture and any(name in lower for name in HEADING_PATTERNS):
            break
        if capture:
            output.append(line)
    return output


def extract_skills(text: str) -> List[str]:
    normalized = normalize_text(text)
    skills = []
    for skill in SKILL_KEYWORDS:
        if skill in normalized and skill not in skills:
            skills.append(skill.title())
    return skills


def extract_education(text: str) -> List[str]:
    normalized = normalize_text(text)
    education = []
    for degree in DEGREE_KEYWORDS:
        if degree in normalized and degree.title() not in education:
            education.append(degree.title())
    return education


def extract_projects(text: str) -> List[str]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    projects = [line for line in lines if any(keyword in line.lower() for keyword in PROJECT_KEYWORDS)]
    return projects[:10]


def extract_certifications(text: str) -> List[str]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    certifications = [line for line in lines if any(keyword in line.lower() for keyword in CERTIFICATION_KEYWORDS)]
    return certifications[:10]


def extract_experience_sections(text: str) -> List[str]:
    return extract_section_lines(text, ["experience", "work experience", "professional experience", "internship"])


def extract_education_sections(text: str) -> List[str]:
    return extract_section_lines(text, ["education", "academic qualifications", "education & qualifications"])


def parse_resume_file(file_bytes: bytes, filename: str) -> Dict[str, object]:
    text = parse_text_file(file_bytes, filename)
    return {
        "raw_text": text,
        "contact": extract_contact_info(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "projects": extract_projects(text),
        "experience": extract_experience_sections(text),
        "certifications": extract_certifications(text),
        "headings": [heading for heading in HEADING_PATTERNS if heading in normalize_text(text)],
        "bullet_count": text.count("- ") + text.count("• ") + text.count("* "),
        "line_count": len([line for line in text.splitlines() if line.strip()]),
    }
