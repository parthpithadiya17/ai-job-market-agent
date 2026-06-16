import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"

st.title("📈 Skill Trends")

response = requests.get(f"{API_URL}/trends/skills")

data = response.json()

skills = data["skill_trends"]

df = pd.DataFrame(list(skills.items()), columns=["Skill", "Count"])

fig = px.bar(df, x="Skill", y="Count", title="Top Skills In Market")

st.plotly_chart(fig, use_container_width=True)

st.dataframe(df, use_container_width=True)
