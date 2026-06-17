import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def format_trend_response(answer):
    trend_type = answer["type"]
    trend_data = answer["data"]
    total_jobs = trend_data.get("total_jobs")

    titles = {
        "skill_trend": ("Market Skill Trends", "skill_trends", "Top Skills"),
        "job_trend": ("Market Job Trends", "job_trends", "Top Jobs"),
        "location_trend": ("Hiring Location Trends", "location_trends", "Top Locations"),
        "experience_trend": (
            "Experience Level Trends",
            "experience_trends",
            "Experience Levels",
        ),
        "salary_trend": ("Salary Trends", "salary_samples", "Salary Samples"),
    }

    title, data_key, section_title = titles[trend_type]
    output = f"### {title}\n\n"

    if total_jobs is not None:
        output += f"**Total Jobs Analysed:** {total_jobs}\n\n"

    output += f"#### {section_title}\n"
    values = trend_data.get(data_key, {})

    if isinstance(values, dict):
        for item, count in list(values.items())[:10]:
            output += f"- {item}: {count}\n"
    else:
        for item in values[:10]:
            output += f"- {item}\n"

    return output

st.set_page_config(
    page_title="AI Market Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Market Assistant")

st.markdown("""
Ask questions about:

- Trending skills
- AI jobs
- Hiring demand
- Market trends
- Technologies
- Temporal insights
""")

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# Chat Input
prompt = st.chat_input(
    "Ask about the job market..."
)

if prompt:

    # User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):

        st.markdown(prompt)

    # Assistant Response
    with st.chat_message("assistant"):

        with st.spinner(
            "Analyzing market data..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/ask",
                    json={
                        "question": prompt
                    },
                    timeout=120
                )

                result = response.json()

                answer = result["answer"]

                # Trend Response
                if answer["type"].endswith("_trend"):

                    output = format_trend_response(answer)
                else:

                    output = answer["data"]

                st.markdown(output)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": output
                    }
                )

            except Exception as e:

                error_message = f"""
❌ Backend Error

{str(e)}
"""

                st.error(error_message)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message
                    }
                )

# Sidebar Examples
with st.sidebar:

    st.header("Example Questions")

    st.markdown("""
**Trend Questions**
- What skills are trending?
- What backend technologies are most demanded?

**Temporal Questions**
- What AI jobs appeared this week?
- What skills trended this month?

**RAG Questions**
- What are the responsibilities of an AI Solutions Manager?
- What skills are companies hiring for?
""")
