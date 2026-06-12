import ollama

def analyze_resume(resume_text, job_description):

    prompt = f"""
    Analyze this resume against the job description.

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Return:
    1. ATS Match Score
    2. Missing Skills
    3. Strengths
    4. Suggestions
    """

    response = ollama.chat(
        model='phi3',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    return response['message']['content']