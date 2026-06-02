<<<<<<< HEAD
import streamlit as st
import pandas as pd
import random
import matplotlib.pyplot as plt
import google.generativeai as genai
from pypdf import PdfReader

def extract_pdf_text(uploaded_file):

    pdf_reader = PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text

st.title("DeliveryIQ AI")
st.caption(
    "AI-powered delivery governance, portfolio health monitoring, and meeting intelligence"
)

api_key = st.text_input(
    "Gemini API Key",
    type="password"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Portfolio",
        "Documents",
        "Ask AI",
        "Meeting Intelligence"
    ]
)

if page == "Dashboard":
    st.header("Executive Dashboard")

elif page == "Portfolio":
    st.header("Project Portfolio")

elif page == "Documents":
    st.header("Project Documents")

elif page == "Ask AI":
    st.header("Ask AI Assistant")

def extract_pdf_text(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


st.set_page_config(
    page_title="AI Delivery War Room",
    page_icon="🚀"
)

if "ai_answer" not in st.session_state:
    st.session_state["ai_answer"] = ""

if "projects" not in st.session_state:
    st.session_state["projects"] = []

if page == "Portfolio":
    
    portfolio_df = pd.DataFrame(
         st.session_state["projects"]
   )

    st.markdown("## Portfolio Dashboard")
    total_projects = len(st.session_state["projects"])

    green_projects = len(
    [p for p in st.session_state["projects"]
     if p["rag"] == "GREEN"]
    )

    amber_projects = len(
    [p for p in st.session_state["projects"]
     if p["rag"] == "AMBER"]
    )

    red_projects = len(
    [p for p in st.session_state["projects"]
     if p["rag"] == "RED"]
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
       st.metric("Projects", total_projects)

    with col2:
       st.metric("Green", green_projects)

    with col3:
       st.metric("Amber", amber_projects)

    with col4:
       st.metric("Red", red_projects)

    st.markdown("---")
    portfolio_health = (
        green_projects * 100
        + amber_projects * 60
        + red_projects * 20
   )

    if total_projects > 0:
       portfolio_health = portfolio_health / total_projects
    else:
       portfolio_health = 0

    st.markdown("### Portfolio Health")

    st.progress(portfolio_health / 100)

    st.write(
        f"Portfolio Health Score: {portfolio_health:.0f}%"
    )

    st.markdown("---")
    st.markdown("## Leadership Attention Required")

    if len(portfolio_df) > 0:
 
          attention_df = portfolio_df[
                  portfolio_df["rag"] != "GREEN"
                 ]

          attention_df = attention_df.sort_values(
                  by="confidence"
          ).head(3)

          st.dataframe(
             attention_df[
             [
                "project_name",
                "rag",
                "confidence",
                "risks",
                "issues",
                "owner"
             ]
          ],
          use_container_width=True
     )
    
    st.markdown("---")
    st.markdown("## Delivery Risk Heatmap")
    if len(st.session_state["projects"]) > 0:

        portfolio_df = pd.DataFrame(
            st.session_state["projects"]
        )

        portfolio_df = portfolio_df.sort_values(
            by="confidence"
        )

        st.dataframe(
            portfolio_df,
            use_container_width=True
        )

    portfolio_df = pd.DataFrame(
          st.session_state["projects"]
         )
    if "confidence" not in portfolio_df.columns:
         portfolio_df["confidence"] = 0

    portfolio_df = portfolio_df.sort_values(
         by="confidence",
         ascending=True
        )


    st.markdown("---")
    st.markdown("## Portfolio Distribution")

     
    if "rag" in portfolio_df.columns:

         rag_counts = portfolio_df["rag"].value_counts()

         fig, ax = plt.subplots()

         ax.pie(
           rag_counts,
           labels=rag_counts.index,
           autopct="%1.0f%%"
        )

         st.pyplot(fig)

    else:
         st.info("No portfolio data available.")
    
 
    if len(st.session_state["projects"]) == 0:
        st.info("No projects available.")
    else:
             for project in st.session_state["projects"]:

                 col1, col2, col3 = st.columns(3)

                 with col1:
                  st.metric(
                     "Project",
                     project["project_name"]
                 )

                 with col2:
                   st.metric(
                     "RAG",
                     project["rag"]
                 )
                 with col3:
                   st.metric(
                     "Confidence",
                     f'{project["confidence"]}%'
                 )

                 st.markdown("---")


if page == "Documents":
     st.subheader("Project Documents")

     sprint_report = st.file_uploader(
         "Upload Sprint Report",
         type="pdf"
     )

     raid_log = st.file_uploader(
         "Upload RAID Log",
         type="pdf"
     )

     meeting_minutes = st.file_uploader(
         "Upload Meeting Minutes",
         type="pdf"
     )

     capacity_report = st.file_uploader(
         "Upload Capacity Report",
         type="pdf"
    )

     project_name = st.text_input(
      "Project Name"
    )

   
     if st.button("Analyze Report"):

         if not api_key:
             st.error("Enter Gemini API Key")
             st.stop()

         sprint_text = ""
         raid_text = ""
         meeting_text = ""
         capacity_text = ""

         if sprint_report:
            sprint_text = extract_pdf_text(sprint_report)

         if raid_log:
            raid_text = extract_pdf_text(raid_log)

         if meeting_minutes:
            meeting_text = extract_pdf_text(meeting_minutes)

         if capacity_report:
            capacity_text = extract_pdf_text(capacity_report)

         combined_text = (
            sprint_text
            + raid_text
            + meeting_text
            + capacity_text
         )  
         st.session_state["document_text"] = combined_text
        
        
        
         st.session_state["document_text"] = combined_text
         st.success("Document text stored")
         
         genai.configure(api_key=api_key)

         model = genai.GenerativeModel("gemini-2.5-flash")

         prompt = f"""
         You are a Senior Delivery Manager.

         Analyze the project documents and provide:

         1. Overall Project Status
         2. Executive Summary
         3. Top Risks
         4. Key Issues
         5. Recommended Actions

         Project Documents:

         {combined_text}
         """




         with st.spinner("Generating Executive Summary..."):
               response = model.generate_content(prompt)

         st.session_state["analysis"] = response.text
         
         combined_lower = combined_text.lower()

         confidence = 100

         if "blocker" in combined_lower:
           confidence -= 20

         if "delay" in combined_lower:
           confidence -= 10

         if "risk" in combined_lower:
           confidence -= 10

         confidence = max(confidence, 0)

         if confidence >= 80:
             rag = "GREEN"
         elif confidence >= 60:
             rag = "AMBER"
         else:
             rag = "RED"

         project_data = {
             "project_name": project_name,
             "rag": rag,
             "confidence": confidence,
             "risks": combined_lower.count("risk"),
             "issues": combined_lower.count("issue"),
             "release_date": "TBD",
             "owner": "Delivery Manager"
         }

         st.session_state["projects"].append(project_data)

         st.success("Project added to portfolio")



         risk_prompt = f"""
         Review the project documents.

         Identify the top risks.

         Return ONLY a markdown table.

         Format:

         | Risk | Severity | Owner |
         |------|----------|-------|
         | Example Risk | High | Client |

         Project Documents:

         {combined_text}
         """

         risk_response = model.generate_content(risk_prompt)

         st.session_state["risk_register"] = risk_response.text
         st.write(st.session_state["risk_register"])
         st.success("Executive summary generated")

 

         st.session_state["sprint_text"] = sprint_text
         st.session_state["raid_text"] = raid_text
         st.session_state["meeting_text"] = meeting_text
         st.session_state["capacity_text"] = capacity_text
     


# Dashboard Metrics
if page == "Dashboard":
    
    if "document_text" not in st.session_state:
        st.warning("Analyze documents first.")
        st.stop()

    combined_text = st.session_state["document_text"]

    risk_count = combined_text.lower().count("risk")
    issue_count = combined_text.lower().count("issue")

    confidence = 100

    if "blocker" in combined_text.lower():
        confidence -= 20

    if "delay" in combined_text.lower():
        confidence -= 10

    if "risk" in combined_text.lower():
        confidence -= 10

    confidence = max(confidence, 0)

    if confidence >= 80:
       health = "Good"
       rag = "🟢 GREEN"

    elif confidence >= 60:
       health = "Medium"
       rag = "🟡 AMBER"

    else:
       health = "Poor"
       rag = "🔴 RED"


     
    col1, col2, col3, col4 = st.columns(4)

    with col1:
      st.metric("RAG Status", rag)

    with col2:
      st.metric("Open Risks", risk_count)

    with col3:
      st.metric("Open Issues", issue_count)
 
    with col4:
      st.metric("Confidence", f"{confidence}%")

    st.markdown("---")

    if confidence < 80:
        st.warning(
            "Leadership Attention Required: Delivery risks detected."
         )
    else:
         st.success(
           "Project appears healthy."
         )

    st.markdown("## Risk Register")

    st.markdown("## Risk Distribution")

    risk_labels = ["High", "Medium", "Low"]
    risk_values = [2, 1, 0]

    fig, ax = plt.subplots()

    ax.pie(
       risk_values,
       labels=risk_labels,
       autopct="%1.0f%%"
    )

    st.pyplot(fig)

    st.markdown("## Capacity Utilization")

    fig, ax = plt.subplots()

    categories = [
       "Planned",
       "Available"
     ]

    values = [
      160,
      109
     ]

    ax.bar(categories, values)

    st.pyplot(fig)

    st.markdown("## Release Readiness")
    readiness = confidence
    st.progress(readiness / 100)

    st.write(
         f"Release Readiness Score: {readiness}%"
     )

    st.markdown("## Risk Register")

    if "risk_register" in st.session_state:
       st.markdown(st.session_state["risk_register"])
    else:
       st.info("No risk register available.")

      
   
    if "analysis" in st.session_state:
        st.write(st.session_state["analysis"])
    else:
        st.info("No executive summary available.")

    
if page == "Ask AI":

    if "document_text" not in st.session_state:
        st.warning("Analyze documents first.")
        st.stop()

 
    question = st.text_input(
            "Ask a question about the uploaded report"
      )

    if st.button("Ask AI"):

        if not question:
            st.warning("Enter a question.")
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
    #      """

        response = model.generate_content(prompt)
        st.session_state["ai_answer"] = response.text

if "ai_answer" in st.session_state:

    st.markdown("## AI Answer")
    st.write(st.session_state["ai_answer"])
    
    
if page == "Meeting Intelligence":

    st.header("Meeting Intelligence")

    meeting_minutes = st.file_uploader(
        "Upload Meeting Minutes",
        type=["pdf"]
    )

    raid_log = st.file_uploader(
        "Upload RAID Log (Optional)",
        type=["pdf"]
    )
   
    if st.button("Generate Meeting Intelligence"):

         if not api_key:
              st.error("Please enter Gemini API Key")
              st.stop()

         if not meeting_minutes:
              st.error("Please upload Meeting Minutes")
              st.stop()
        
   
         minutes_text = extract_pdf_text(meeting_minutes)

         raid_text = ""

         if raid_log:
             raid_text = extract_pdf_text(raid_log)
        
         genai.configure(api_key=api_key)

         model = genai.GenerativeModel("gemini-2.5-flash")
    
         prompt = f"""
Analyse the meeting minutes and RAID log.

Return ONLY the following sections:

# Decisions Made
# Actions Agreed
# Risks Mentioned
# Escalations Needed
# Owners

# Governance Gaps
- Actions with no owner
- Risks with no mitigation
- Decisions not recorded in RAID

Be concise and executive-friendly.
Use bullet points.
Do not include introductions, disclaimers, or role descriptions.

Meeting Minutes:
{minutes_text}

RAID Log:
{raid_text}
"""
         with st.spinner("Generating Meeting Intelligence..."):
              response = model.generate_content(prompt)

         st.markdown("## Meeting Intelligence Output")
=======
import streamlit as st
import pandas as pd
import random
import matplotlib.pyplot as plt
import google.generativeai as genai
from pypdf import PdfReader

def extract_pdf_text(uploaded_file):

    pdf_reader = PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text

st.title("DeliveryIQ AI")
st.caption(
    "AI-powered delivery governance, portfolio health monitoring, and meeting intelligence"
)

api_key = st.text_input(
    "Gemini API Key",
    type="password"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Portfolio",
        "Documents",
        "Ask AI",
        "Meeting Intelligence"
    ]
)

if page == "Dashboard":
    st.header("Executive Dashboard")

elif page == "Portfolio":
    st.header("Project Portfolio")

elif page == "Documents":
    st.header("Project Documents")

elif page == "Ask AI":
    st.header("Ask AI Assistant")

def extract_pdf_text(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


st.set_page_config(
    page_title="AI Delivery War Room",
    page_icon="🚀"
)

if "ai_answer" not in st.session_state:
    st.session_state["ai_answer"] = ""

if "projects" not in st.session_state:
    st.session_state["projects"] = []

if page == "Portfolio":
    
    portfolio_df = pd.DataFrame(
         st.session_state["projects"]
   )

    st.markdown("## Portfolio Dashboard")
    total_projects = len(st.session_state["projects"])

    green_projects = len(
    [p for p in st.session_state["projects"]
     if p["rag"] == "GREEN"]
    )

    amber_projects = len(
    [p for p in st.session_state["projects"]
     if p["rag"] == "AMBER"]
    )

    red_projects = len(
    [p for p in st.session_state["projects"]
     if p["rag"] == "RED"]
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
       st.metric("Projects", total_projects)

    with col2:
       st.metric("Green", green_projects)

    with col3:
       st.metric("Amber", amber_projects)

    with col4:
       st.metric("Red", red_projects)

    st.markdown("---")
    portfolio_health = (
        green_projects * 100
        + amber_projects * 60
        + red_projects * 20
   )

    if total_projects > 0:
       portfolio_health = portfolio_health / total_projects
    else:
       portfolio_health = 0

    st.markdown("### Portfolio Health")

    st.progress(portfolio_health / 100)

    st.write(
        f"Portfolio Health Score: {portfolio_health:.0f}%"
    )

    st.markdown("---")
    st.markdown("## Leadership Attention Required")

    if len(portfolio_df) > 0:
 
          attention_df = portfolio_df[
                  portfolio_df["rag"] != "GREEN"
                 ]

          attention_df = attention_df.sort_values(
                  by="confidence"
          ).head(3)

          st.dataframe(
             attention_df[
             [
                "project_name",
                "rag",
                "confidence",
                "risks",
                "issues",
                "owner"
             ]
          ],
          use_container_width=True
     )
    
    st.markdown("---")
    st.markdown("## Delivery Risk Heatmap")
    if len(st.session_state["projects"]) > 0:

        portfolio_df = pd.DataFrame(
            st.session_state["projects"]
        )

        portfolio_df = portfolio_df.sort_values(
            by="confidence"
        )

        st.dataframe(
            portfolio_df,
            use_container_width=True
        )

    portfolio_df = pd.DataFrame(
          st.session_state["projects"]
         )
    if "confidence" not in portfolio_df.columns:
         portfolio_df["confidence"] = 0

    portfolio_df = portfolio_df.sort_values(
         by="confidence",
         ascending=True
        )


    st.markdown("---")
    st.markdown("## Portfolio Distribution")

     
    if "rag" in portfolio_df.columns:

         rag_counts = portfolio_df["rag"].value_counts()

         fig, ax = plt.subplots()

         ax.pie(
           rag_counts,
           labels=rag_counts.index,
           autopct="%1.0f%%"
        )

         st.pyplot(fig)

    else:
         st.info("No portfolio data available.")
    
 
    if len(st.session_state["projects"]) == 0:
        st.info("No projects available.")
    else:
             for project in st.session_state["projects"]:

                 col1, col2, col3 = st.columns(3)

                 with col1:
                  st.metric(
                     "Project",
                     project["project_name"]
                 )

                 with col2:
                   st.metric(
                     "RAG",
                     project["rag"]
                 )
                 with col3:
                   st.metric(
                     "Confidence",
                     f'{project["confidence"]}%'
                 )

                 st.markdown("---")


if page == "Documents":
     st.subheader("Project Documents")

     sprint_report = st.file_uploader(
         "Upload Sprint Report",
         type="pdf"
     )

     raid_log = st.file_uploader(
         "Upload RAID Log",
         type="pdf"
     )

     meeting_minutes = st.file_uploader(
         "Upload Meeting Minutes",
         type="pdf"
     )

     capacity_report = st.file_uploader(
         "Upload Capacity Report",
         type="pdf"
    )

     project_name = st.text_input(
      "Project Name"
    )

   
     if st.button("Analyze Report"):

         if not api_key:
             st.error("Enter Gemini API Key")
             st.stop()

         sprint_text = ""
         raid_text = ""
         meeting_text = ""
         capacity_text = ""

         if sprint_report:
            sprint_text = extract_pdf_text(sprint_report)

         if raid_log:
            raid_text = extract_pdf_text(raid_log)

         if meeting_minutes:
            meeting_text = extract_pdf_text(meeting_minutes)

         if capacity_report:
            capacity_text = extract_pdf_text(capacity_report)

         combined_text = (
            sprint_text
            + raid_text
            + meeting_text
            + capacity_text
         )  
         st.session_state["document_text"] = combined_text
        
        
        
         st.session_state["document_text"] = combined_text
         st.success("Document text stored")
         
         genai.configure(api_key=api_key)

         model = genai.GenerativeModel("gemini-2.5-flash")

         prompt = f"""
         You are a Senior Delivery Manager.

         Analyze the project documents and provide:

         1. Overall Project Status
         2. Executive Summary
         3. Top Risks
         4. Key Issues
         5. Recommended Actions

         Project Documents:

         {combined_text}
         """




         with st.spinner("Generating Executive Summary..."):
               response = model.generate_content(prompt)

         st.session_state["analysis"] = response.text
         


         risk_prompt = f"""
         Review the project documents.

         Identify the top risks.

         Return ONLY a markdown table.

         Format:

         | Risk | Severity | Owner |
         |------|----------|-------|
         | Example Risk | High | Client |

         Project Documents:

         {combined_text}
         """

         risk_response = model.generate_content(risk_prompt)

         st.session_state["risk_register"] = risk_response.text
         st.write(st.session_state["risk_register"])
         st.success("Executive summary generated")

 

         st.session_state["sprint_text"] = sprint_text
         st.session_state["raid_text"] = raid_text
         st.session_state["meeting_text"] = meeting_text
         st.session_state["capacity_text"] = capacity_text
     


# Dashboard Metrics
if page == "Dashboard":
    
    if "document_text" not in st.session_state:
        st.warning("Analyze documents first.")
        st.stop()

    combined_text = st.session_state["document_text"]

    risk_count = combined_text.lower().count("risk")
    issue_count = combined_text.lower().count("issue")

    confidence = 100

    if "blocker" in combined_text.lower():
        confidence -= 20

    if "delay" in combined_text.lower():
        confidence -= 10

    if "risk" in combined_text.lower():
        confidence -= 10

    confidence = max(confidence, 0)

    if confidence >= 80:
       health = "Good"
       rag = "🟢 GREEN"

    elif confidence >= 60:
       health = "Medium"
       rag = "🟡 AMBER"

    else:
       health = "Poor"
       rag = "🔴 RED"


     
    col1, col2, col3, col4 = st.columns(4)

    with col1:
      st.metric("RAG Status", rag)

    with col2:
      st.metric("Open Risks", risk_count)

    with col3:
      st.metric("Open Issues", issue_count)
 
    with col4:
      st.metric("Confidence", f"{confidence}%")

    st.markdown("---")

    if confidence < 80:
        st.warning(
            "Leadership Attention Required: Delivery risks detected."
         )
    else:
         st.success(
           "Project appears healthy."
         )

    st.markdown("## Risk Register")

    st.markdown("## Risk Distribution")

    risk_labels = ["High", "Medium", "Low"]
    risk_values = [2, 1, 0]

    fig, ax = plt.subplots()

    ax.pie(
       risk_values,
       labels=risk_labels,
       autopct="%1.0f%%"
    )

    st.pyplot(fig)

    st.markdown("## Capacity Utilization")

    fig, ax = plt.subplots()

    categories = [
       "Planned",
       "Available"
     ]

    values = [
      160,
      109
     ]

    ax.bar(categories, values)

    st.pyplot(fig)

    st.markdown("## Release Readiness")
    readiness = confidence
    st.progress(readiness / 100)

    st.write(
         f"Release Readiness Score: {readiness}%"
     )

    st.markdown("## Risk Register")

    if "risk_register" in st.session_state:
       st.markdown(st.session_state["risk_register"])
    else:
       st.info("No risk register available.")

      
   
    if "analysis" in st.session_state:
        st.write(st.session_state["analysis"])
    else:
        st.info("No executive summary available.")

    
if page == "Ask AI":

    if "document_text" not in st.session_state:
        st.warning("Analyze documents first.")
        st.stop()

 
    question = st.text_input(
            "Ask a question about the uploaded report"
      )

    if st.button("Ask AI"):

        if not question:
            st.warning("Enter a question.")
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
    #      """

        response = model.generate_content(prompt)
        st.session_state["ai_answer"] = response.text

if "ai_answer" in st.session_state:

    st.markdown("## AI Answer")
    st.write(st.session_state["ai_answer"])
    
    
if page == "Meeting Intelligence":

    st.header("Meeting Intelligence")

    meeting_minutes = st.file_uploader(
        "Upload Meeting Minutes",
        type=["pdf"]
    )

    raid_log = st.file_uploader(
        "Upload RAID Log (Optional)",
        type=["pdf"]
    )
   
    if st.button("Generate Meeting Intelligence"):

         if not api_key:
              st.error("Please enter Gemini API Key")
              st.stop()

         if not meeting_minutes:
              st.error("Please upload Meeting Minutes")
              st.stop()
        
   
         minutes_text = extract_pdf_text(meeting_minutes)

         raid_text = ""

         if raid_log:
             raid_text = extract_pdf_text(raid_log)
        
         genai.configure(api_key=api_key)

         model = genai.GenerativeModel("gemini-2.5-flash")
    
         prompt = f"""
Analyse the meeting minutes and RAID log.

Return ONLY the following sections:

# Decisions Made
# Actions Agreed
# Risks Mentioned
# Escalations Needed
# Owners

# Governance Gaps
- Actions with no owner
- Risks with no mitigation
- Decisions not recorded in RAID

Be concise and executive-friendly.
Use bullet points.
Do not include introductions, disclaimers, or role descriptions.

Meeting Minutes:
{minutes_text}

RAID Log:
{raid_text}
"""
         with st.spinner("Generating Meeting Intelligence..."):
              response = model.generate_content(prompt)

         st.markdown("## Meeting Intelligence Output")
>>>>>>> 8938b81c0b6fc8f0243da1ed3b1ada836ee7d232
         st.markdown(response.text)