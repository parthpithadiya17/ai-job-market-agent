from langgraph.graph import StateGraph, END

from app.graph.state import GraphState

from app.graph.nodes import (
    classify_node,
    skill_trend_node,
    job_trend_node,
    location_trend_node,
    experience_trend_node,
    salary_trend_node,
    rag_node,
)

from app.agents.date_parser import extract_days


workflow = StateGraph(GraphState)


workflow.add_node("classify", classify_node)

workflow.add_node("skill_trend", skill_trend_node)

workflow.add_node("job_trend", job_trend_node)

workflow.add_node("location_trend", location_trend_node)

workflow.add_node("experience_trend", experience_trend_node)

workflow.add_node("salary_trend", salary_trend_node)

workflow.add_node("rag", rag_node)


def route(state):

    question = state["question"]

    if extract_days(question):
        return "rag"

    query_type = state["query_type"]

    routes = {
        "skill_trend": "skill_trend",
        "job_trend": "job_trend",
        "location_trend": "location_trend",
        "experience_trend": "experience_trend",
        "salary_trend": "salary_trend",
        "rag": "rag",
    }

    return routes.get(query_type, "rag")


workflow.set_entry_point("classify")


workflow.add_conditional_edges("classify", route)


workflow.add_edge("skill_trend", END)

workflow.add_edge("job_trend", END)

workflow.add_edge("location_trend", END)

workflow.add_edge("experience_trend", END)

workflow.add_edge("salary_trend", END)

workflow.add_edge("rag", END)


graph = workflow.compile()
