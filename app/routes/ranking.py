from fastapi import APIRouter

router = APIRouter()

@router.get("/ranking")
def get_ranking():

    return {
        "candidates": [
            {
                "name": "Rahul_Resume.pdf",
                "score": 92
            },
            {
                "name": "Candidate2.pdf",
                "score": 85
            },
            {
                "name": "Candidate3.pdf",
                "score": 78
            }
        ]
    }