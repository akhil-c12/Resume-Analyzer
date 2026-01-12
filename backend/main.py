import os
from fastapi import FastAPI, UploadFile, File
from resumescreener import extract_text
from rank_resumes import score_single_resume

app = FastAPI(title="AI Resume Screener")

@app.post("/analyze-resume/")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = ""
):
    contents = await resume.read()
    file_path = f"temp_{resume.filename}"

    try:
        with open(file_path, "wb") as f:
            f.write(contents)

        resume_text = extract_text(file_path)
    finally:
        # Clean up the uploaded file
        if os.path.exists(file_path):
            os.remove(file_path)

    # Use the shared scoring logic
    result = score_single_resume(resume_text, job_description)

    return result
