import json
import re

from app.services.groq_service import client


PROMPT = """
Analyze this job posting and return ONLY valid JSON.

Schema:c

{{
    "skills": [],
    "experience_level": "",
    "job_type": "",
    "salary_range": "",
    "summary": ""
}}

Job Posting:

{job_text}
"""


def analyze_job(job_text: str):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": PROMPT.format(
                    job_text=job_text
                )
            }
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    # remove markdown json block if present
    content = re.sub(r"```json", "", content)
    content = re.sub(r"```", "", content)

    return json.loads(content.strip())