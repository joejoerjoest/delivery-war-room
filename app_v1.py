import streamlit as st
import google.generativeai as genai

st.set_page_config(
    page_title="AI Delivery War Room",
    page_icon="🚀"
)

st.title("AI Delivery War Room")

api_key = st.text_input(
    "Gemini API Key",
    type="password"
)

project_name = st.text_input(
    "Project Name"
)

velocity = st.number_input(
    "Sprint Velocity",
    value=30
)

open_risks = st.number_input(
    "Open Risks",
    value=2
)

open_defects = st.number_input(
    "Open Defects",
    value=5
)

release_status = st.selectbox(
    "Release Status",
    ["On Track", "At Risk", "Delayed"]
)

if st.button("Generate AI Executive Summary"):

    if not api_key:
        st.error("Please enter Gemini API Key")
        st.stop()

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are a Senior Delivery Manager.

Analyze the following project data.

Provide:

1. Overall Project Status
2. Executive Summary
3. Top Risks
4. Recommended Actions

Project Name: {project_name}
Sprint Velocity: {velocity}
Open Risks: {open_risks}
Open Defects: {open_defects}
Release Status: {release_status}
"""

    with st.spinner("Analyzing Project..."):
        response = model.generate_content(prompt)

    st.markdown("## AI Analysis")

    st.write(response.text)