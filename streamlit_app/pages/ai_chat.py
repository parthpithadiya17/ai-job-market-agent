import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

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
                if answer["type"] == "trend":

                    trend_data = answer["data"]

                    output = f"""
### 📈 Market Trend Analysis

**Total Jobs Analysed:** {trend_data['total_jobs']}

#### Top Skills
"""

                    for skill, count in list(
                        trend_data["skill_trends"].items()
                    )[:10]:

                        output += (
                            f"- {skill}: {count}\n"
                        )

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