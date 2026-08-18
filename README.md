# 🧠 ResearchMind — Multi-Agent Research System

> An AI-powered research system that uses specialized agents and LLM chains to search the web, extract information, generate a structured research report, and automatically critique the result.

ResearchMind takes a research topic from the user and runs it through a multi-step AI pipeline:

**Search → Read → Write → Critique**

The project combines **LangChain, LangGraph, Groq, Tavily, BeautifulSoup, and Streamlit** to create an interactive end-to-end research workflow.

---

## 🚀 Live Demo

🔗 **Coming soon**

The project will be deployed as a public Streamlit application so anyone can test the complete research pipeline directly from their browser.

---

## ✨ Features

### 🔎 Search Agent

Uses the **Tavily API** to search the web for recent and relevant information.

It returns:

- Article titles
- URLs
- Search snippets
- Relevant web sources

### 📖 Reader Agent

The Reader Agent uses **BeautifulSoup4** and **Requests** to extract readable content from relevant web pages.

### ✍️ Writer Chain

The gathered research is passed to an LLM-powered writing chain that generates a structured research report containing:

- Introduction
- Key findings
- Conclusion
- Sources

### 🔬 Critic Chain

The generated report is automatically reviewed by another LLM chain.

The critic evaluates:

- Report quality
- Strengths
- Areas for improvement
- Overall score
- Final verdict

### 💻 Interactive Dashboard

The entire pipeline is exposed through a **Streamlit web interface**.

Users can:

1. Enter a research topic
2. Start the research pipeline
3. Monitor the pipeline
4. Read the generated report
5. View critic feedback
6. Inspect raw search results
7. Inspect scraped content
8. Download the report as Markdown

---

# 🏗️ Architecture

```text
                         USER
                           │
                           ▼
                  ┌─────────────────┐
                  │    Streamlit    │
                  │       UI        │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │ Research        │
                  │ Pipeline        │
                  └────────┬────────┘
                           │
             ┌─────────────┴─────────────┐
             ▼                           ▼
      ┌──────────────┐           ┌──────────────┐
      │ Search Agent │           │ Reader Agent │
      │              │           │              │
      │    Tavily    │           │ BeautifulSoup│
      └──────┬───────┘           └──────┬───────┘
             │                           │
             └─────────────┬─────────────┘
                           ▼
                  ┌─────────────────┐
                  │   Writer Chain  │
                  │                 │
                  │ Groq LLM        │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │   Critic Chain  │
                  │                 │
                  │ Report Review   │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │ Final Research  │
                  │     Report      │
                  └─────────────────┘


🧠 How It Works

Given a topic such as:

Impact of AI agents on software development

ResearchMind performs the following workflow:

Step 1 — Search

The Search Agent uses Tavily to find recent and relevant web sources.

Step 2 — Read

The Reader Agent identifies relevant information and extracts deeper content from webpages.

Step 3 — Write

The Writer Chain combines the search results and scraped content to generate a structured research report.

Step 4 — Critique

The Critic Chain evaluates the generated report and provides:

Score
Strengths
Areas to Improve
Verdict

The final result is displayed inside the Streamlit dashboard.

🛠️ Tech Stack
Technology	Purpose
Python	Core programming language
Streamlit	Interactive web interface
LangChain	LLM orchestration
LangGraph	Agent workflow ecosystem
Groq	LLM inference
Llama 3.3 70B	Research and reasoning model
Tavily	Web search
BeautifulSoup4	Web scraping
Requests	HTTP requests
python-dotenv	Environment variable management
📂 Project Structure
First-Multi-Agent-Project/
│
├── app.py              # Streamlit application
├── agents.py           # Search/Reader agents + Writer/Critic chains
├── pipeline.py         # Research pipeline orchestration
├── tools.py            # Tavily search + web scraping tools
│
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Git ignored files
└── README.md           # Documentation
⚙️ Getting Started
1. Clone the repository
git clone https://github.com/AdityaKaushik11/First-Multi-Agent-Project.git
cd First-Multi-Agent-Project
2. Create a virtual environment
macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
Windows
python -m venv .venv
.venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
🔑 API Keys

ResearchMind requires two API keys.

Groq

Used for LLM inference.

Create an API key from:

https://console.groq.com/

Tavily

Used for web search.

Create an API key from:

https://tavily.com/

4. Configure environment variables

Create a .env file in the project root:

GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key

You can use .env.example as a template.

⚠️ Never commit your .env file or expose your API keys publicly.

▶️ Run the Application

Start the Streamlit application:

streamlit run app.py

Streamlit will provide a local URL similar to:

http://localhost:8501

Open it in your browser.

🧪 Example Topics

Try topics such as:

Impact of AI agents on software development
Latest advancements in fusion energy
CRISPR gene editing developments
Future of autonomous vehicles
📊 Output

ResearchMind provides four result views:

📄 Research Report

The generated research report containing:

Introduction
Key findings
Conclusion
Sources
🧐 Critic Feedback

An automated evaluation of the generated report.

🔍 Search Results

The raw information returned by Tavily.

📰 Scraped Content

The deeper webpage content extracted by the Reader Agent.

The final report can also be downloaded as a Markdown file.

🔐 Environment Variables
Variable	Required	Purpose
GROQ_API_KEY	Yes	Groq LLM API access
TAVILY_API_KEY	Yes	Tavily web search
🚧 Future Improvements
 Public live deployment
 Streaming agent execution
 More specialized research agents
 Parallel web research
 Better source verification
 PDF report generation
 Persistent research history
 Citation extraction
 Human-in-the-loop review
 Research memory
 Improved error handling and retry mechanisms
🎯 Learning Goals

This project was built to explore practical implementations of:

Multi-agent AI systems
Tool-using agents
LLM orchestration
LangChain
LangGraph
Prompt engineering
Web search
Web scraping
Automated report generation
LLM-based evaluation
Streamlit application development
👨‍💻 Author

Aditya Kaushik

Computer Science Engineering Student

GitHub:

https://github.com/AdityaKaushik11

⭐ If you find this project interesting, consider giving the repository a star!