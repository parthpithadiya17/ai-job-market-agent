from app.agents.retriever import retrieve_jobs
from app.services.groq_service import client
from app.services.langfuse import langfuse


def answer_question(db, question):
    trace = langfuse.trace(name="rag_query",input={"question":question})
    results = retrieve_jobs(db=db, query=question, top_k=5)

    context = ""
    for score, job in results:
        context += f"""
Title: {job.title}

Source: {job.source}

Job Description:
{job.content[:1500]}

---------------
"""

    prompt = f"""
You are a Senior AI Job Market Analyst.

Your task is to answer questions using ONLY the provided job postings.

Instructions:

- Extract actual skills, tools, frameworks, technologies and requirements.
- Ignore company descriptions, benefits and marketing content.
- If multiple jobs mention the same skill, highlight it as a recurring trend.
- Prefer concrete technologies over generic statements.
- Mention evidence from retrieved jobs.
- If information is not available, say so.

Context:

{context}

Question:

{question}

Output Format:

Summary:
<short answer>

Key Skills/Technologies:
- Skill 1
- Skill 2
- Skill 3

Evidence:
- Job A mentioned ...
- Job B mentioned ...
"""

    generation = trace.generation(
        name="groq_generation",
        model="llama-3.3-70b-versatile",
        input=prompt
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}]
    )
    answer = response.choices[0].message.content

    generation.end(output=answer)
    return answer
