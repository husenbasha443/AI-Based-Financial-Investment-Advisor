---

```md
# 💰 CrewAI Finance Advisor

A **multi-agent AI system built using CrewAI** that simulates a **Finance Advisor team**.  
The system uses **specialized AI agents** to analyze financial data, provide insights, and generate structured financial advice.

This project demonstrates **agent collaboration, task orchestration, and workflow design** using CrewAI.

---

## 🚀 Project Objective

To build an **AI-powered Finance Advisor** where multiple agents collaborate to:

- Analyze financial information
- Provide investment or savings insights
- Explain recommendations in a beginner-friendly manner

---

## 🧠 Architecture Overview

```

User Query
↓
Finance Research Agent
↓
Financial Analysis Agent
↓
Advisory Writer Agent
↓
Final Financial Advice

```

Each agent has a **specific role**, similar to a real financial advisory firm.

---

## 📁 Project Structure

```

crewai_finance_advisor/
│
├── knowledge/                 # Domain knowledge / documents (optional)
│
├── src/crewai_finance_advisor/
│   ├── config/                # Agent & task configuration (YAML / future use)
│   │
│   ├── tools/                 # Custom tools (API, calculator, etc.)
│   │   └── **init**.py
│   │
│   ├── crew.py                # Crew orchestration (agents + tasks)
│   ├── main.py                # Entry point (run the crew)
│   └── **init**.py
│
├── tests/                     # Unit tests (optional)
│
├── .env                       # API keys (OpenAI, etc.)
├── .gitignore
├── pyproject.toml             # Dependencies & project config
└── README.md

```

---

## 🧩 Core Components Explained

### 1️⃣ Agents
Agents represent **AI professionals**, such as:
- Finance Researcher
- Financial Analyst
- Advisory Writer

Each agent has:
- Role
- Goal
- Backstory
- LLM configuration

---

### 2️⃣ Tasks
Tasks define **what work needs to be done**, such as:
- Research financial data
- Analyze risks and opportunities
- Generate user-friendly advice

Each task is assigned to **one agent**.

---

### 3️⃣ Crew
The crew coordinates:
- Which agent runs first
- Task execution order
- Context sharing between agents

---

## ⚙️ Prerequisites

Before running the project, ensure you have:

- Python **3.10+**
- pip or poetry
- OpenAI API key (or supported LLM provider)

---

## 🔐 Environment Setup

Create a `.env` file in the project root:

```

OPENAI_API_KEY=your_api_key_here

````

---

## 📦 Installation

```bash
# Create virtual environment
python -m venv .venv

# Activate it (Windows)
.venv\Scripts\activate

# Activate it (Mac/Linux)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
````

*or if using pyproject.toml*

```bash
pip install .
```

---

## ▶️ How to Run the Project

```bash
python src/crewai_finance_advisor/main.py
```

You will see agents executing step-by-step and producing a **final financial recommendation**.

---

## 🧪 Example Use Case

**Input:**

```
I earn ₹40,000 per month and want to save for the future.
```








## 👨‍💻 Author

**Husen Basha**


---

