AI Executive Productivity Assistant

An AI-powered multi-agent executive assistant designed to automate productivity tasks such as scheduling meetings, drafting professional emails, performing research, and tracking productivity analytics.

This system integrates LLM-powered agents, vector memory, authentication, and workflow orchestration to simulate a real executive productivity assistant.

Features

User Authentication System

Secure signup and login functionality using SQLite database.

Meeting Scheduling

Schedule meetings with date and time.

Stored per user with productivity tracking.

AI Email Generation

Automatically draft professional emails.

AI Research Assistant

Generate structured research responses using LLM.

Multi-Agent Architecture

Intent detection agent

Planner agent

Email agent

Research agent

Vector Memory

Uses ChromaDB with semantic embeddings to store conversation history.

Productivity Dashboard

Shows number of meetings scheduled

Weekly productivity score

System Architecture
User
 │
 ▼
Chainlit UI
 │
 ▼
Authentication Layer
 │
 ▼
Intent Detection Agent
 │
 ▼
Planner Agent
 │
 ├── Email Agent
 │
 ├── Research Agent
 │
 └── Scheduling Module
 │
 ▼
Vector Memory (ChromaDB)
 │
 ▼
Groq LLaMA-3 Model

The system routes user requests through an intent-based multi-agent pipeline that dynamically executes specialized tasks.

Tech Stack
Component	Technology
Language	Python
LLM	Groq LLaMA-3
Framework	LangChain
Agent Orchestration	LangGraph
Vector Database	ChromaDB
Embeddings	HuggingFace Sentence Transformers
UI	Chainlit
Database	SQLite
Project Structure
Ai-Executive-Assistant
│
├── agents/
│   ├── email_agent.py
│   ├── research_agent.py
│   ├── intent_agent.py
│   └── planner_agent.py
│
├── graph/
│   └── workflow.py
│
├── memory/
│   └── vector_store.py
│
├── app.py
├── config.py
├── database.py
├── database_auth.py
├── user_profile.py
│
├── requirements.txt
├── .env.example
└── README.md
Installation

Clone the repository:

git clone https://github.com/Pushpita11/ai-executive-assistant.git

Navigate to the project directory:

cd ai-executive-assistant

Create virtual environment:

python -m venv venv

Activate virtual environment:

Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt
Environment Variables

Create a .env file in the project root.

Example:

GROQ_API_KEY=your_api_key_here

You can obtain an API key from Groq.

Running the Application

Start the Chainlit app:

chainlit run app.py

The application will run at:

http://localhost:8000
Example Commands

After login you can use commands like:

Schedule meeting 2026-02-21 14:30
Write an email requesting a project update
Explain the concept of Retrieval Augmented Generation
dashboard
Future Improvements

Calendar integration

AI meeting conflict detection

Advanced productivity analytics

Voice-based scheduling

Cloud deployment

Author

Pushpita Kundu

GitHub:
https://github.com/Pushpita11