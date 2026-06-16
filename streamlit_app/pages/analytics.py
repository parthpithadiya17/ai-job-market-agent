import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Analytics", page_icon="📊", layout="wide")

st.title("📊 Market Analytics Dashboard")

try:
    # -----------------------
    # Stats
    # -----------------------

    stats = requests.get(f"{API_URL}/stats").json()

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Total Jobs", stats["total_jobs"])

    with c2:
        st.metric("Jobs With Skills", stats["jobs_with_skills"])

    st.divider()

    # -----------------------
    # Skills
    # -----------------------

    st.subheader("🔥 Top Skills")

    skill_data = requests.get(f"{API_URL}/trends/skills").json()

    skill_df = pd.DataFrame(
        list(skill_data["skill_trends"].items()), columns=["Skill", "Count"]
    )

    fig = px.bar(skill_df.head(15), x="Skill", y="Count", title="Top Skills")

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------
    # Jobs
    # -----------------------

    st.subheader("💼 Top Job Roles")

    job_data = requests.get(f"{API_URL}/trends/jobs").json()

    job_df = pd.DataFrame(
        list(job_data["job_trends"].items()), columns=["Role", "Count"]
    )

    fig = px.bar(job_df.head(15), x="Role", y="Count", title="Top Job Roles")

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------
    # Experience
    # -----------------------

    st.subheader("🎯 Experience Demand")

    exp_data = requests.get(f"{API_URL}/trends/experience").json()

    exp_df = pd.DataFrame(
        list(exp_data["experience_trends"].items()), columns=["Experience", "Count"]
    )

    fig = px.pie(
        exp_df, names="Experience", values="Count", title="Experience Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------
    # Locations
    # -----------------------

    st.subheader("🌍 Hiring Locations")

    location_data = requests.get(f"{API_URL}/trends/location").json()

    location_df = pd.DataFrame(
        list(location_data["location_trends"].items()), columns=["Location", "Count"]
    )

    fig = px.bar(
        location_df.head(15), x="Location", y="Count", title="Top Hiring Locations"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------
    # Sources
    # -----------------------

    st.subheader("🌐 Job Sources")

    source_data = requests.get(f"{API_URL}/trends/sources").json()

    source_df = pd.DataFrame(
        list(source_data["source_trends"].items()), columns=["Source", "Count"]
    )

    fig = px.pie(source_df, names="Source", values="Count", title="Source Distribution")

    st.plotly_chart(fig, use_container_width=True)

except Exception as e:
    st.error("Failed to connect backend.")

    st.exception(e)
