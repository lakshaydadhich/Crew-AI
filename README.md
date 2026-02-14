# 🚀 AI Career Intelligence System (CrewAI + Gemini)

A **multi-agent AI system** that provides complete career insights for any job role using **CrewAI**, **Google Gemini**, real-time **web search**, and **memory**, wrapped inside a **Streamlit web app**.

---

## 📌 What This Project Does

Given a job role (e.g., *Data Scientist*, *ML Engineer*, *Product Analyst*), the system:

1. Identifies required technical & soft skills  
2. Fetches real salary data (India + Global) using web search  
3. Analyzes job market demand & future trends  
4. Generates a 6–12 month learning roadmap  
5. Produces a structured, professional career report  
6. Remembers previous interactions (session memory)

This is **not a chatbot** — it’s an **AI agent orchestration system**.

---

## 🧠 Tech Stack

- **CrewAI** – Multi-agent orchestration  
- **Google Gemini** – Large Language Model  
- **DuckDuckGo Search** – Real-time web data  
- **Streamlit** – Web UI  
- **Python** – Core implementation  

---

## 🏗️ Architecture Overview

```

User (Streamlit UI)
↓
CrewAI Orchestrator
↓
Multiple Specialized Agents
↓
Web Search Tool (Salary / Market Data)
↓
Gemini LLM
↓
Memory Context
↓
Final Career Report

```

---

## 👥 Agents in the System

| Agent | Responsibility |
|------|---------------|
| Career Research Agent | Extracts required skills |
| Salary Analyst Agent | Fetches real salary data |
| Market Analyst Agent | Analyzes demand & trends |
| Roadmap Planner Agent | Creates learning roadmap |
| Report Writer Agent | Generates final report |

---

## 📂 Project Structure

```

career_ai_app/
│
├── app.py              # Streamlit UI
├── crew_system.py      # Agents, Tasks, Crew logic
├── tools.py            # Web search tool
├── memory_store.py     # In-memory context storage
├── .env                # API keys
└── requirements.txt

````

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/ai-career-intelligence.git
cd ai-career-intelligence
````

### 2️⃣ Install Dependencies

```bash
pip install crewai[google-genai] streamlit duckduckgo-search python-dotenv
```

### 3️⃣ Add Gemini API Key

Create a `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open browser at:

```
http://localhost:8501
```

---

## 🖥️ Example Usage

**Input**

```
Job Role: Data Scientist
```

**Output**

* Skills required
* Salary range (India + Global)
* Market demand analysis
* 6–12 month roadmap
* Professional report

---

## 💡 Key Features

✔ Multi-agent collaboration
✔ Real-time web search
✔ Memory-aware responses
✔ Modular & extensible design
✔ Production-ready architecture

---



## 🚀 Future Enhancements

* Persistent memory (SQLite / Vector DB)
* Streaming responses
* PDF report export
* Authentication
* Deployment (Render / AWS)
* MCP / Tool server integration

---

## 👨‍💻 Author

**Lakshay Dadhich**
Data Science | AI Agents | LLM Systems



```

---



```
