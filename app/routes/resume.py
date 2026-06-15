from fastapi import APIRouter, UploadFile, File
from pypdf import PdfReader
from app.utils.skill_extractor import extract_skills
import os

router = APIRouter()

UPLOAD_FOLDER = "uploads"

@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    pdf = PdfReader(file_path)

    text = ""

    for page in pdf.pages:
        text += page.extract_text() or ""

    skills = extract_skills(text)

    return {
        "filename": file.filename,
        "skills_found": skills,
        "extracted_text": text[:500]
    }
        
    