import os
from typing import Optional

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from backend.analyzer import analyze_resume
from backend.keyword_extractor import extract_keywords
from backend.parser import parse_resume_file, parse_text_file

app = FastAPI(title="AI Resume ATS Analyzer")

# CORS configuration - allow multiple origins for development and production
allowed_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:5173",  # Vite default port
    "http://127.0.0.1:5173",
]

# Add production domains from environment variable
production_domains = os.getenv("ALLOWED_ORIGINS", "").split(",")
allowed_origins.extend([domain.strip() for domain in production_domains if domain.strip()])

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    try:
        content = await file.read()
        resume_data = parse_resume_file(content, file.filename)
        return {"success": True, "resume": resume_data}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/extract-keywords")
async def extract_keywords_endpoint(
    jd_text: Optional[str] = Form(None),
    jd_file: Optional[UploadFile] = File(None)
):
    text = jd_text or ""
    if jd_file is not None:
        content = await jd_file.read()
        text = parse_text_file(content, jd_file.filename)

    if not text:
        raise HTTPException(status_code=400, detail="Job description text or file is required")

    keywords = extract_keywords(text)
    return {"keywords": keywords}


@app.post("/analyze")
async def analyze_endpoint(
    resume_file: UploadFile = File(...),
    jd_text: Optional[str] = Form(None),
    jd_file: Optional[UploadFile] = File(None)
):
    if jd_text is None and jd_file is None:
        raise HTTPException(status_code=400, detail="Job description text or file is required")

    resume_bytes = await resume_file.read()
    jd_text_final = jd_text or ""
    if jd_file is not None:
        jd_bytes = await jd_file.read()
        jd_text_final = parse_text_file(jd_bytes, jd_file.filename)

    try:
        report = analyze_resume(resume_bytes, resume_file.filename, jd_text_final)
        return report
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/generate-report")
async def generate_report_endpoint(
    resume_file: UploadFile = File(...),
    jd_text: Optional[str] = Form(None),
    jd_file: Optional[UploadFile] = File(None)
):
    return await analyze_endpoint(resume_file=resume_file, jd_text=jd_text, jd_file=jd_file)
