import json
import os
import re
from concurrent.futures import ThreadPoolExecutor, TimeoutError

try:
    import ollama
except ImportError:
    ollama = None

COMMON_SKILLS = [
    "Python", "Java", "C#", "C++", "SQL", "NoSQL", "PostgreSQL", "MySQL", "MongoDB",
    "Docker", "Kubernetes", "AWS", "Azure", "GCP", "FastAPI", "Flask", "Django",
    "Pandas", "NumPy", "scikit-learn", "TensorFlow", "PyTorch", "Power BI", "Tableau",
    "JavaScript", "TypeScript", "React", "Vue", "Angular", "HTML", "CSS", "Git",
    "REST", "GraphQL", "Linux", "CI/CD", "Jenkins", "Azure DevOps", "Spark", "Hadoop"
]


def extract_skills(text: str) -> list[str]:
    normalized = text.lower()
    found = []

    for skill in COMMON_SKILLS:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, normalized):
            found.append(skill)

    return sorted(set(found))


def analyze_fallback(resume_text: str, job_description: str) -> dict:
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))
    matching = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)

    score = int(len(matching) / max(len(job_skills), 1) * 100) if job_skills else 0

    job_matching = f"{score}% match with the job description"

    strengths = []
    if "Python" in resume_skills:
        strengths.append("Python programming experience")
    if "SQL" in resume_skills or "NoSQL" in resume_skills:
        strengths.append("Database query and data modeling knowledge")
    if "FastAPI" in resume_skills or "Django" in resume_skills or "Flask" in resume_skills:
        strengths.append("Web backend framework experience")
    if not strengths:
        strengths.append("Resume contains foundational technical skills")

    suggestions = []
    if missing:
        suggestions.append("Add the missing skills from the job description.")
        for skill in missing[:4]:
            suggestions.append(f"Include a project or achievement that uses {skill}.")
    else:
        suggestions.append("Your resume already covers the core skills in the job description.")

    return {
        "score": score,
        "matching_skills": matching,
        "job_matching": job_matching,
        "missing_skills": missing,
        "strengths": strengths,
        "suggestions": suggestions,
    }


def _chat_with_ollama(model: str, prompt: str) -> str:
    if ollama is None:
        raise RuntimeError("Ollama is not installed")

    response = ollama.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        keep_alive=10,
    )

    if hasattr(response, "message") and hasattr(response.message, "content"):
        return response.message.content
    if isinstance(response, dict):
        return response.get("message", {}).get("content", "")
    return str(response)


def analyze_resume(resume_text: str, job_description: str) -> dict:
    model = os.getenv("OLLAMA_MODEL", "llama3")

    prompt = f"""
You are an expert ATS Resume Analyzer.

Resume:
{resume_text}

Job Description:
{job_description}

Compare the resume against the job description. Return only valid JSON with these fields:
- score: integer from 0 to 100
- matching_skills: list of strings
- missing_skills: list of strings
- strengths: list of strings
- suggestions: list of strings
- job_matching: string describing how well the resume matches the job description

Example:
{{
  "score": 85,
  "matching_skills": ["Python", "FastAPI"],
    "job_matching": "Strong match with the job description",
  "missing_skills": ["AWS", "Docker"],
  "strengths": ["Strong backend experience"],
  "suggestions": ["Add cloud deployment projects"]
}}
"""

    executor = ThreadPoolExecutor(max_workers=1)
    try:
        future = executor.submit(_chat_with_ollama, model, prompt)
        content = future.result(timeout=10)

        parsed = json.loads(content)
        if isinstance(parsed, dict):
            return parsed
    except TimeoutError:
        return analyze_fallback(resume_text, job_description)
    except Exception:
        return analyze_fallback(resume_text, job_description)
    finally:
        executor.shutdown(wait=False)

    return analyze_fallback(resume_text, job_description)
