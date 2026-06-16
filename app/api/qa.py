from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.schemas.query import QueryRequest

from app.db.database import get_db

from app.agents.qna import answer_question
from app.agents.query_engine import process_question

router = APIRouter()

@router.post("/ask")
def ask_question(request: QueryRequest,db:Session = Depends(get_db)):
    answer = process_question(db=db,question=request.question)

    return {
        "question":request.question,
        "answer":answer
    } 