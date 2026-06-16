import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Experience Trends", page_icon="🎯", layout="wide")

st.title("🎯 Experience Trends")

try:
    data = requests.get(f"{API_URL}/trends/experience").json()

    st.metric("Total Jobs", data["total_jobs"])

    exp_df = pd.DataFrame(
        list(data["experience_trends"].items()), columns=["Experience", "Count"]
    )

    st.subheader("Experience Distribution")

    fig = px.bar(exp_df, x="Experience", y="Count", title="Demand by Experience Level")

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Raw Data")

    st.dataframe(exp_df, use_container_width=True)

except Exception as e:
    st.error("Unable to load experience trends.")

    st.exception(e)
