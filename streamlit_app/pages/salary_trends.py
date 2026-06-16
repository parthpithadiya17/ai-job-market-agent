import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Salary Trends", page_icon="💰", layout="wide")

st.title("💰 Salary Trends")

try:
    data = requests.get(f"{API_URL}/trends/salary").json()

    st.metric("Total Jobs Analyzed", data["total_jobs"])

    salaries = data.get("salary_samples", [])

    if not salaries:
        st.warning("No salary information available in current job dataset.")

    else:
        salary_df = pd.DataFrame(salaries, columns=["Salary"])

        st.subheader("Salary Samples")

        st.dataframe(salary_df, use_container_width=True)

        counts = salary_df["Salary"].value_counts().reset_index()

        counts.columns = ["Salary", "Count"]

        st.subheader("Most Common Salary Ranges")

        fig = px.bar(
            counts.head(15), x="Salary", y="Count", title="Salary Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Top Salary Mentions")

        st.dataframe(counts, use_container_width=True)

except Exception as e:
    st.error("Unable to load salary data.")

    st.exception(e)
