from pydantic import BaseModel
from fastapi import APIRouter

from app.services.rag_service import answer_from_project_docs

router = APIRouter(prefix="/ai", tags=["ai"])


class AskDocsRequest(BaseModel):
    question: str


@router.post("/ask-docs")
def ask_docs(request: AskDocsRequest):
    return answer_from_project_docs(request.question)
