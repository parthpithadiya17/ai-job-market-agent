import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.title("🔍 Job Explorer")

query = st.text_input(
    "Search Jobs"
)

response = requests.get(
    f"{API_URL}/jobs/search",
    params={
        "q": query
    }
)

jobs = response.json()

for job in jobs:

    with st.expander(
        job["title"]
    ):

        st.write(
            f"Source: {job['source']}"
        )

        st.write(
            f"Skills: {job['skills']}"
        )

        st.link_button(
            "Open Job",
            job["url"]
        )