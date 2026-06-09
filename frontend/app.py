import sys
import os
import streamlit as st
import pandas as pd
import random
import datetime

# ---------------------------
# Fix backend import issue
# ---------------------------

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from backend.rag import search_documents
from backend.chatbot import ask_llm
import backend.analyzer as analyzer

# ---------------------------
# Page Config
# ---------------------------

st.set_page_config(
    page_title="AI Maintenance Wizard",
    page_icon="⚙️",
    layout="wide"
)

# ---------------------------
# Session State
# ---------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "logs" not in st.session_state:
    st.session_state.logs = []

# ---------------------------
# Sidebar
# ---------------------------

with st.sidebar:
    st.title("⚙️ System Information")

    st.success("AI Engine: Groq")
    st.success("Embeddings: HuggingFace")
    st.success("Vector Database: FAISS")
    st.success("Status: Online")

    st.divider()

    st.subheader("Project Features")

    st.markdown("""
    - Predictive Maintenance
    - Fault Diagnosis
    - Root Cause Analysis
    - Risk Assessment
    - Maintenance Recommendations
    - AI Knowledge Assistant
    - Sensor Monitoring
    - Maintenance Reports
    """)

# ---------------------------
# Header
# ---------------------------

st.title("⚙️ AI Maintenance Wizard")

st.markdown("""
### Intelligent Maintenance Decision Support System

**Features:**
- Predictive Maintenance
- Fault Diagnosis
- Root Cause Analysis
- Remaining Useful Life (RUL)
- Risk Assessment
- AI-powered Knowledge Assistant
""")

uploaded_file = st.file_uploader(
    "Upload Maintenance Manual",
    type=["pdf"]
)

if uploaded_file:
    st.success("PDF Uploaded Successfully")

st.divider()


# ---------------------------
# Equipment Dashboard
# ---------------------------

st.subheader("Equipment Dashboard")

col1, col2, col3 = st.columns(3)

health = 100
risk_level = "Low"
rul_value = "1000+ Hours"

if len(st.session_state.logs) > 0:

    latest_log = st.session_state.logs[-1]

    risk_level = latest_log["Risk"]
    rul_value = latest_log["RUL"]

    if risk_level == "Critical":
        health = 10

    elif risk_level == "High":
        health = 40

    elif risk_level == "Medium":
        health = 70

    else:
        health = 100

with col1:
    st.metric(
        "Equipment Health",
        f"{health}%"
    )

with col2:
    st.metric(
        "Risk Level",
        risk_level
    )

with col3:
    st.metric(
        "Remaining Useful Life",
        rul_value
    )

if health >= 90:
    st.success("""
Equipment Status

• Equipment operating normally
• No critical alerts detected
• Maintenance schedule up to date
""")

elif health >= 50:
    st.warning("""
Equipment Status

• Minor degradation detected
• Maintenance recommended
• Monitor operating conditions
""")

else:
    st.error("""
Equipment Status

• Critical condition detected
• Immediate maintenance required
• Failure risk is high
""")

st.divider()

st.subheader("Project Workflow")

st.info("""
📡 Sensor Data (Temperature & Vibration)
        ↓
🔍 Fault Diagnosis
        ↓
🧠 Root Cause Analysis
        ↓
⚠️ Risk Assessment
        ↓
⏳ Remaining Useful Life (RUL) Prediction
        ↓
🔧 Maintenance Recommendations
        ↓
📄 Maintenance Report Generation
        ↓
🤖 AI Maintenance Assistant (RAG + LLM)
""")

st.divider()

# ---------------------------
# Sensor Trends
# ---------------------------

st.subheader("Sensor Trends")

sensor_data = pd.DataFrame({
    "Temperature": [
        random.randint(50, 100)
        for _ in range(20)
    ],
    "Vibration": [
        random.randint(2, 12)
        for _ in range(20)
    ]
})

st.line_chart(
    sensor_data,
    use_container_width=True
)

st.divider()

# ---------------------------
# AI Assistant
# ---------------------------
st.subheader("About the Project")

st.info("""
AI Maintenance Wizard is an intelligent predictive maintenance system that analyzes equipment health using temperature and vibration data.

Key Capabilities:
• Fault Diagnosis
• Root Cause Analysis
• Risk Assessment
• Remaining Useful Life Prediction
• Maintenance Recommendations
• AI Knowledge Assistant
""")

st.subheader("AI Maintenance Assistant")

question = st.text_area(
    "Ask a maintenance question",
    height=120
)

if st.button(
    "Analyze Question",
    use_container_width=True
):

    if question:

        with st.spinner(
            "Searching knowledge base..."
        ):

            docs = search_documents(question)

            context = "\n".join(
                [
                    doc.page_content
                    for doc in docs
                ]
            )

            answer = ask_llm(
                context,
                question
            )

        st.success(answer)

        st.session_state.chat_history.append(
            {
                "question": question,
                "answer": answer
            }
        )

        feedback = st.radio(
            "Was this answer useful?",
            ["Yes", "No"],
            key="feedback"
        )

        if feedback:
            st.success(
                "Feedback Recorded"
            )

        with st.expander(
            "Retrieved Context"
        ):
            st.text(context)

    else:
        st.warning(
            "Please enter a question."
        )

st.divider()

# ---------------------------
# Chat History
# ---------------------------

st.subheader("Conversation History")

for chat in st.session_state.chat_history:

    st.write(
        "Question:",
        chat["question"]
    )

    st.write(
        "Answer:",
        chat["answer"]
    )

    st.divider()

# ---------------------------
# Fault Analysis
# ---------------------------

st.subheader("Risk Classification")

st.markdown("""
🟢 **Low Risk** → Equipment Healthy

🟡 **Medium Risk** → Maintenance Recommended

🟠 **High Risk** → Inspection Required

🔴 **Critical Risk** → Immediate Action Required
""")

temperature = st.number_input(
    "Temperature (°C)",
    min_value=0,
    max_value=200,
    value=50
)

vibration = st.number_input(
    "Vibration Level",
    min_value=0,
    max_value=20,
    value=5
)

if temperature > 90:
    st.error("High Temperature Alert")

if vibration > 8:
    st.error("High Vibration Alert")

if st.button("Analyze Fault"):

    result = analyzer.analyze_fault(
        temperature,
        vibration
    )

    if result["risk"] == "Critical":
        st.error(
            f"🚨 {result['fault']} detected | Risk: {result['risk']}"
        )

    elif result["risk"] == "High":
        st.warning(
            f"⚠️ {result['fault']} detected | Risk: {result['risk']}"
        )

    elif result["risk"] == "Medium":
        st.warning(
            f"🔧 {result['fault']} detected | Risk: {result['risk']}"
        )

    else:
        st.success(
            f"✅ {result['fault']} | Risk: {result['risk']}"
        )

    st.subheader("Equipment Status")
    st.write(result["status"])
    st.subheader("Probable Fault")
    st.write(result["fault"])

    st.subheader("Root Cause Analysis")

    for cause in result["root_cause"]:
        st.write(f"• {cause}")

    st.subheader("Remaining Useful Life (RUL)")
    st.info(result["rul"])

    st.subheader("Urgency")
    st.warning(result["urgency"])

    st.subheader("Immediate Actions")

    for action in result["immediate_actions"]:
        st.write(f"• {action}")

    st.subheader("Maintenance Recommendations")

    for rec in result["recommendations"]:
        st.write(f"• {rec}")


    new_log = {
    "Time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "Temperature": temperature,
    "Vibration": vibration,
    "Risk": result["risk"],
    "Fault": result["fault"],
    "RUL": result["rul"]
}

    st.session_state.logs.append(new_log)



# ---------------------------
# Maintenance Logbook
# ---------------------------

if st.button("🗑️ Clear Logbook"):
    st.session_state.logs = []
    st.rerun()

st.subheader("Maintenance Logbook")

if len(st.session_state.logs) > 0:

    df_logs = pd.DataFrame(st.session_state.logs)

    st.dataframe(
        df_logs,
        use_container_width=True,
        hide_index=True
    )


# ---------------------------
# Maintenance Report
# ---------------------------


if len(st.session_state.logs) > 0:

    latest_log = st.session_state.logs[-1]

    report = f"""
========================================
AI MAINTENANCE WIZARD REPORT
========================================

Generated Time:
{latest_log['Time']}

----------------------------------------
SENSOR DATA
----------------------------------------

Temperature:
{latest_log['Temperature']} °C

Vibration:
{latest_log['Vibration']}

----------------------------------------
FAULT ANALYSIS
----------------------------------------

Fault:
{latest_log['Fault']}

Risk Level:
{latest_log['Risk']}

Remaining Useful Life:
{latest_log['RUL']}

----------------------------------------
SYSTEM STATUS
----------------------------------------

Generated by AI Maintenance Wizard

Predictive Maintenance
Root Cause Analysis
Risk Assessment
Maintenance Recommendations

========================================
END OF REPORT
========================================
"""

    st.download_button(
        "Download Maintenance Report",
        report,
        file_name="maintenance_report.txt"
    )

    st.divider()

    st.caption(
    "AI Maintenance Wizard | Tata Steel Hackathon Round 2 | Predictive Maintenance & Fault Diagnosis"
)
    
    st.divider()

    st.success(
    "✅ Maintenance Decision Support System Ready"
)