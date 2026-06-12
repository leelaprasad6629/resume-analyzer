import json
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from app.services.analyzer import analyze_resume
from app.services.parser import extract_text_from_pdf_bytes

app = FastAPI()

origins = [
    "http://localhost:8501",
    "http://127.0.0.1:8501"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Resume Analyzer API Running"}


@app.post("/analyze")
async def analyze_resume_endpoint(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    pdf_bytes = await file.read()
    resume_text = extract_text_from_pdf_bytes(pdf_bytes)
    analysis = analyze_resume(resume_text, job_description)

    if isinstance(analysis, str):
        try:
            return json.loads(analysis)
        except Exception:
            return {
                "score": 0,
                "matching_skills": [],
                "missing_skills": [],
                "strengths": [],
                "suggestions": [analysis]
            }

    return analysis
