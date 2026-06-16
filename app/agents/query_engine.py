from app.agents.router import detect_query_type

from app.agents.date_parser import extract_days
from app.services.trend_service import get_skill_trends

from app.agents.qna import answer_question
from app.agents.temporal_qna import answer_temporal_question
from app.services.trend_service import get_job_trends
from app.graph.workflow import graph

def process_question(db, question):
    result = graph.invoke(
        {
            "question":question,
            "db":db
        }
    )
    return result["answer"]