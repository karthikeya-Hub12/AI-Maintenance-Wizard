# ⚙️ AI Maintenance Wizard

### Intelligent Maintenance Decision Support System for Steel Manufacturing

---

## 📌 Problem Statement

Steel manufacturing plants rely on complex and highly interconnected equipment systems. Unplanned downtime can lead to:

* Production losses
* Increased maintenance costs
* Safety risks
* Operational inefficiencies

Maintenance engineers often depend on multiple disconnected sources such as:

* Equipment Manuals
* Maintenance SOPs
* Failure Reports
* Historical Maintenance Logs
* Sensor Data

The objective is to provide a unified AI-powered maintenance decision-support platform.

---

## 🚀 Solution Overview

AI Maintenance Wizard combines:

* Predictive Maintenance
* Fault Diagnosis
* Root Cause Analysis
* Remaining Useful Life (RUL) Prediction
* Risk Assessment
* AI-powered Maintenance Assistant
* Maintenance Reporting

The platform helps maintenance engineers identify equipment issues faster and make informed maintenance decisions.

---

## 🖼️ Application Screenshots

### 🏠 Dashboard Overview

Displays equipment health, risk level, remaining useful life (RUL), workflow pipeline, and overall system status.

![Dashboard Overview](assets/dashboard_overview.png)

---

### 📊 Project Workflow & Sensor Monitoring

Shows the maintenance workflow from sensor input to maintenance recommendations along with real-time sensor trend visualization.

![Project Workflow & Sensor Monitoring](assets/workflow_sensor_monitoring.png)

---

### 🚨 Fault Diagnosis & Risk Classification

Detects equipment abnormalities, generates alerts, classifies risk levels, and identifies probable faults.

![Fault Diagnosis & Risk Classification](assets/critical_fault_detection.png)

---

### 🔍 Root Cause Analysis & Maintenance Recommendations

Provides explainable diagnostics, probable root causes, urgency assessment, immediate actions, and maintenance recommendations.

![Root Cause Analysis & Recommendations](assets/root_cause_analysis.png)

---

### 🤖 AI Maintenance Assistant (RAG + LLM)

Supports natural language interaction using equipment manuals, SOPs, and maintenance knowledge through Retrieval-Augmented Generation (RAG).

![AI Maintenance Assistant](assets/ai_maintenance_assistant.png)

---

### 📋 Digital Maintenance Logbook & Reporting

Maintains maintenance history, fault records, risk levels, RUL tracking, and downloadable maintenance reports.

![Maintenance Logbook & Reporting](assets/maintenance_logbook.png)

---

---

## ✨ Key Features

### Predictive Maintenance

* Equipment health monitoring
* Early abnormality detection
* Failure risk assessment

### Fault Diagnosis

* Automated fault identification
* Risk classification
* Failure explanation

### Root Cause Analysis

* Explainable diagnostics
* Probable failure causes

### Remaining Useful Life (RUL)

* Equipment life estimation
* Maintenance planning support

### Maintenance Recommendations

* Immediate actions
* Long-term recommendations
* Corrective maintenance guidance

### AI Maintenance Assistant

* Natural language interaction
* Knowledge retrieval from manuals
* Context-aware maintenance support

### Maintenance Reports

* Downloadable maintenance reports
* Digital maintenance logbook

---

## 🏗️ System Architecture

```text
User
 │
 ▼
Streamlit Web Application
 │
 ├── Sensor Inputs
 │      ├── Temperature
 │      └── Vibration
 │
 ├── Fault Analysis Engine
 │      ├── Fault Diagnosis
 │      ├── Root Cause Analysis
 │      ├── Risk Assessment
 │      ├── RUL Prediction
 │      └── Maintenance Recommendations
 │
 ├── Maintenance Logbook
 │
 └── AI Maintenance Assistant
         │
         ▼
      RAG Pipeline
         │
         ├── FAISS Vector Database
         ├── Equipment Manuals
         └── Groq LLM
```

---

## 🛠️ Technology Stack

### Frontend

* Streamlit

### Backend

* Python

### AI & NLP

* Groq LLM
* LangChain
* HuggingFace Embeddings

### Knowledge Base

* FAISS Vector Database
* Retrieval-Augmented Generation (RAG)

### Data Processing

* Pandas

---

## 📂 Project Structure

```text
AI-Maintenance-Wizard/
│
├── backend/
│   ├── analyzer.py
│   ├── chatbot.py
│   └── rag.py
│
├── frontend/
│   └── app.py
│
├── vector_db/
├── data/
├── reports/
├── assets/
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <repository-url>
cd AI-Maintenance-Wizard
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

```bash
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure API Key

Create `.env`

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

### Run Application

```bash
cd frontend
streamlit run app.py
```

---

## 🧪 Sample Test Scenarios

| Temperature | Vibration | Risk     |
| ----------- | --------- | -------- |
| 50          | 5         | Low      |
| 80          | 6         | Medium   |
| 95          | 5         | High     |
| 100         | 10        | Critical |

---

## 📈 Expected Outcomes

* Reduced unplanned downtime
* Faster maintenance response
* Improved diagnostic accuracy
* Proactive maintenance planning
* Improved equipment reliability

---

## 🔮 Future Enhancements

* IoT Integration
* Real-Time Alerting
* Feedback-Based Learning
* Spare Parts Optimization
* Predictive ML Models
* Plant-Wide Equipment Monitoring

---

## 👨‍💻 Developed For

**Tata Steel Hackathon**

AI Maintenance Wizard – Intelligent Maintenance Decision Support System
