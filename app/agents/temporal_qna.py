from app.agents.temporal_retriever import (
    retrieve_jobs_by_date
)

from app.services.groq_service import (
    client
)


def answer_temporal_question(
    db,
    question,
    days
):

    results = retrieve_jobs_by_date(
        db=db,
        query=question,
        days=days,
        top_k=3
    )

    context = ""

    for score, job in results:

        context += f"""
Title:
{job.title}

Skills:
{job.skills}

Description:
{job.content[:500]}

----------------
"""

    prompt = f"""
You are an AI Job Market Analyst.

Analyze only the jobs from the
provided time period.

Context:

{context}

Question:

{question}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    return response.choices[0].message.content