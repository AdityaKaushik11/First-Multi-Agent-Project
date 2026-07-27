# 🧠 ResearchMind — Multi-Agent Research System

ResearchMind is an AI-powered multi-agent research platform built with **LangChain**, **LangGraph**, and **Streamlit**. It coordinates four specialized AI agents to automate deep-dive research, web scraping, report generation, and automated editorial review on any given topic.

---

## ✨ Features

- **🔎 Search Agent**: Uses Tavily API to gather recent, highly relevant web results, URLs, and snippets.
- **📖 Reader Agent**: Extracts and cleans core text content from key web pages using BeautifulSoup4.
- **✍️ Writer Chain**: Generates structured, professional research reports including findings, analysis, and cited sources.
- **🔬 Critic Chain**: Automatically reviews and scores the report on clarity, depth, and factual backing.
- **💻 Interactive Dashboard**: Streamlit-based UI displaying real-time agent execution status and structured tab outputs.

---

## 🛠️ Tech Stack

- **Framework**: LangChain, LangGraph
- **LLM Engine**: Groq (`llama-3.3-70b-versatile`)
- **Web Search & Scraping**: Tavily API, BeautifulSoup4, Requests
- **UI & Frontend**: Streamlit
- **Language**: Python 3.10+

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python 3.10 or higher installed.

### 2. Installation

Clone the repository:
```bash
git clone [https://github.com/AdityaKaushik11/First-Multi-Agent-Project.git](https://github.com/AdityaKaushik11/First-Multi-Agent-Project.git)
cd First-Multi-Agent-Project
