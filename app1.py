import streamlit as st
import google.generativeai as genai
import streamlit as st

st.set_page_config(
    page_title="AI Delivery War Room",
    page_icon="🚀",
    layout="wide"
)

api_key = st.text_input(
    "Gemini API Key",
    type="password"
)


st.title("🚀 AI Delivery War Room")

st.subheader("Project Health Assessment")

project_name = st.text_input("Project Name")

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

if st.button("Generate Executive Summary"):

    if not api_key:
        st.error("Please enter your Gemini API Key")
        st.stop()

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are an experienced Delivery Manager.

Analyze the following project metrics and provide:

1. Overall Status (Green/Amber/Red)
2. Key Risks
3. Executive Summary
4. Recommended Actions

Project Name: {project_name}

Sprint Velocity: {velocity}

Open Risks: {open_risks}

Open Defects: {open_defects}

Release Status: {release_status}
"""

    with st.spinner("Analyzing Project..."):

        response = model.generate_content(prompt)

        st.markdown("## AI Executive Summary")

        st.write(response.text)


    st.markdown("## Recommended Actions")

    if overall == "RED":
        st.error(
            "Immediate escalation required. Review release plan and allocate additional resources."
        )

    elif overall == "AMBER":
        st.warning(
            "Monitor project closely and review mitigation plans."
        )

    else:
        st.success(
            "Project is healthy and progressing as planned."
        )