import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader

st.set_page_config(
    page_title="AI Delivery War Room",
    page_icon="🚀"
)

st.title("Jonathan's AI Delivery War Room")

api_key = st.text_input(
    "Gemini API Key",
    type="password"
)

uploaded_file = st.file_uploader(
    "Upload Sprint Report",
    type=["pdf"]
)

if st.button("Analyze Report"):

    if not api_key:
        st.error("Enter Gemini API Key")
        st.stop()

    if not uploaded_file:
        st.error("Upload a PDF")
        st.stop()

    reader = PdfReader(uploaded_file)

    document_text = ""

    for page in reader.pages:
        document_text += page.extract_text()

    st.session_state["document_text"] = document_text    

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are a Program Manager.

Analyze the sprint report below.

Provide:

1. Executive Summary
2. Overall Status
3. Top Risks
4. Dependencies
5. Recommended Actions

Sprint Report:

{document_text}
"""

    with st.spinner("Analyzing..."):
        response = model.generate_content(prompt)

    st.markdown("## AI Analysis")

    st.write(response.text)

question = st.text_input(
    "Ask a question about the uploaded report"
)

if st.button("Ask AI"):

    if "document_text" not in st.session_state:
        st.error("Please analyze a report first.")
        st.stop()

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")
 
    prompt = f"""
You are a Program Manager.

Document:

{st.session_state["document_text"]}

Question:

{question}

Provide a concise and professional answer.
"""

    response = model.generate_content(prompt)

    st.markdown("## AI Answer")

    st.write(response.text)    