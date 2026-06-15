from fastapi import FastAPI
from app.routes.resume import router as resume_router
from app.routes.matcher import router as matcher_router
from app.routes.ranking import router as ranking_router

app = FastAPI()

app.include_router(resume_router)
app.include_router(matcher_router)
app.include_router(ranking_router)

@app.get("/")
def home():
    return {
        "message": "Resume Screening System is Running Successfully!"
    }