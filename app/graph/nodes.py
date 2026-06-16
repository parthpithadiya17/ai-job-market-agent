from app.agents.router import detect_query_type

from app.agents.qna import answer_question

from app.services import langfuse
from app.services.trend_service import (
    get_skill_trends,
    get_job_title_trends,
    get_location_trends,
    get_experience_trends,
    get_salary_trends,
)


# ---------------------------------
# Classifier Node
# ---------------------------------


def classify_node(state):

    query_type = detect_query_type(state["question"])

    state["query_type"] = query_type

    langfuse.event(
        name="query_routing",
        metadata={
            "question":state["question"],
            "query_type":query_type
        }
    )

    return state


# ---------------------------------
# Skill Trend Node
# ---------------------------------


def skill_trend_node(state):

    db = state["db"]

    result = get_skill_trends(db)

    state["answer"] = {"type": "skill_trend", "data": result}

    return state


# ---------------------------------
# Job Trend Node
# ---------------------------------


def job_trend_node(state):

    db = state["db"]

    result = get_job_title_trends(db)

    state["answer"] = {"type": "job_trend", "data": result}

    return state


# ---------------------------------
# Location Trend Node
# ---------------------------------


def location_trend_node(state):

    db = state["db"]

    result = get_location_trends(db)

    state["answer"] = {"type": "location_trend", "data": result}

    return state


# ---------------------------------
# Experience Trend Node
# ---------------------------------


def experience_trend_node(state):

    db = state["db"]

    result = get_experience_trends(db)

    state["answer"] = {"type": "experience_trend", "data": result}

    return state


# ---------------------------------
# Salary Trend Node
# ---------------------------------


def salary_trend_node(state):

    db = state["db"]

    result = get_salary_trends(db)

    state["answer"] = {"type": "salary_trend", "data": result}

    return state


# ---------------------------------
# RAG Node
# ---------------------------------


def rag_node(state):

    db = state["db"]

    result = answer_question(db, state["question"])

    state["answer"] = {"type": "rag", "data": result}

    return state
