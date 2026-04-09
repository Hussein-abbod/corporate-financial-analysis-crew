# 📊 Corporate Financial Analysis Crew

Welcome to the **Corporate Financial Analysis Crew**! This project utilizes [CrewAI](https://crewai.com) and the powerful **Groq** LLM API to autonomously pull, contrast, and analyze financial data for companies worldwide using Yahoo Finance APIs.

## 🌟 Overview

The engine acts as a dynamic corporate analyst. Unlike traditional static scripts, this Crew intelligently parses English queries, extracts factual financial statements entirely autonomously, performs comparisons, and drafts executive summaries. 

### Why Use This?
- **Speed & Efficiency & free API**: Leverages `Llama-3.3-70B-Versatile` driven by Groq for maximum throughput.
- **Strictly Factual**: The system is hardcoded to *only* accept answers from the real Yahoo Finance API (`yfinance`). It is expressly forbidden from hallucinating market data or using internal parameters.
- **Context Window Aware**: Operates under strict prompts to pass only exact bulleted statements between agents, saving token volume and execution speed.

## 🛠 Architecture

The Crew is composed of 3 core Agents, operating sequentially:
1. **Data Gatherer** (`data_gatherer`): Connects to Yahoo Finance to pull explicit numbers, financial statements, and historical data. Returns facts as succinct bullet points.
2. **Financial Analyst** (`financial_analyst`): Reviews the gathered data to deduce winners, discrepancies, and perform logical financial comparisons.
3. **Report Writer** (`report_writer`): Crafts the final structured output. (Note: if data is unavailable, the writer rejects producing a hallucinated report).


## 🚀 Getting Started

Ensure you have Python >=3.10 and **[uv](https://docs.astral.sh/uv/)** installed.

### 1. Install Dependencies
Navigate to the root directory and install everything:
```bash
uv sync
```

### 2. Configure Environment
Create or open the `.env` file in the root folder and add your Groq API Key:
```env
GROQ_API_KEY=gsk_your_groq_api_key
```

### 3. Run the Crew via CLI 
You can trigger the analysis via the CLI by passing your natural-language inquiry:

```bash
uv run run_crew "Compare the financial operating income of Apple (AAPL) and Meta (META)."
```

### 4. Run the Web interface 🖥️
For a better experience, you can use the built-in Gradio UI:

```bash
uv run ui.py
```
This will open a simple interface in your browser where you can ask questions about stocks and receive formatted research reports.


## ⚙️ Customization

- Modifying Agents: Edit `src/research_crew/config/agents.yaml`
- Modifying Tasks: Edit `src/research_crew/config/tasks.yaml`
- Adding APIs: Incorporate custom python tool-functions inside `src/research_crew/tools/custom_tool.py`

*Powered by CrewAI, Groq, and Yahoo Finance.*
