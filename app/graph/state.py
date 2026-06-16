from typing import TypedDict
from sqlalchemy.orm import Session

class GraphState(TypedDict):
    question: str
    db:Session
    query_type: str
    answer: str