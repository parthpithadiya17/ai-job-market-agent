import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Market Intelligence", page_icon="📊", layout="wide")

st.title("📊 AI Market Intelligence Dashboard")

try:
    # --------------------------------
    # Metrics
    # --------------------------------

    stats = requests.get(f"{API_URL}/stats").json()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Jobs", stats["total_jobs"])

    with col2:
        st.metric("Jobs With Skills", stats["jobs_with_skills"])

    st.divider()

    # --------------------------------
    # Recent Jobs
    # --------------------------------

    st.subheader("🔥 Latest Jobs")

    jobs = requests.get(f"{API_URL}/jobs/recent").json()

    for job in jobs[:10]:
        with st.expander(f"💼 {job['title']}"):
            c1, c2 = st.columns(2)

            with c1:
                st.write(f"**Source:** {job.get('source', 'N/A')}")

                st.write(f"**Location:** {job.get('location', 'Unknown')}")

                st.write(f"**Experience:** {job.get('experience', 'Not Specified')}")

            with c2:
                st.write(f"**Salary:** {job.get('salary', 'Not Available')}")

                st.write(f"**Job URL:**")

                st.link_button("Apply Now", job["url"])

            st.markdown("### Skills")

            skills = job.get("skills", [])

            if skills:
                st.write(", ".join(skills))

            else:
                st.write("No skills extracted")

    st.divider()

    # --------------------------------
    # Quick Market Summary
    # --------------------------------

    st.subheader("📈 Quick Market Summary")

    trends = requests.get(f"{API_URL}/trends/skills").json()

    skills = trends["skill_trends"]

    top_skills = list(skills.items())[:10]

    for skill, count in top_skills:
        st.write(f"• {skill}: {count}")

except Exception as e:
    st.error("Backend connection failed.")

    st.exception(e)
