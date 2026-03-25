# 🤖 Autonomous Research Agent (LangChain)

An AI-powered research agent that autonomously investigates a topic using web search and Wikipedia, then generates a structured professional report.

## 📋 Features

- **ReAct Agent** — Uses LangChain's ReAct (Reasoning + Acting) agent pattern for autonomous decision-making.
- **Web Search Tool** — Searches the internet via DuckDuckGo for current, up-to-date information.
- **Wikipedia Knowledge Tool** — Retrieves structured background knowledge from Wikipedia.
- **Structured Report** — Automatically generates a professional report with Cover Page, Introduction, Key Findings, Challenges, Future Scope, and Conclusion.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│                  main.py                    │
│          (Entry Point / CLI)                │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│                 agent.py                    │
│       (ReAct Agent + LLM + Prompt)          │
│                                             │
│   ┌─────────────┐    ┌──────────────────┐   │
│   │  ChatOpenAI  │    │  AgentExecutor   │   │
│   │  (gpt-4o-mini) │  │  (ReAct loop)    │   │
│   └─────────────┘    └──────────────────┘   │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│                tools.py                     │
│         (Research Tools)                    │
│                                             │
│   ┌───────────────┐  ┌──────────────────┐   │
│   │  DuckDuckGo   │  │    Wikipedia     │   │
│   │  Web Search   │  │  Knowledge Tool  │   │
│   └───────────────┘  └──────────────────┘   │
└─────────────────────────────────────────────┘
```

## 🚀 Setup & Usage

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-...
```

### 3. Run the Agent

```bash
python main.py
```

You will be prompted to enter a research topic. Press Enter to use the default topic ("Impact of AI in Healthcare").

### 4. Output

- The report is printed to the console.
- The report is also saved to **`report_output.md`**.

## 📁 Project Structure

```
Assignment 2 Agentic AI/
├── main.py            # Entry point
├── agent.py           # ReAct agent logic & prompt
├── tools.py           # Web Search & Wikipedia tools
├── requirements.txt   # Python dependencies
├── .env.example       # API key template
├── .env               # Your API key (not committed)
└── README.md          # This file
```

## 📄 Report Format

The generated report includes:

| Section          | Description                              |
|-----------------|------------------------------------------|
| 📄 Cover Page    | Title, subtitle, and agent info          |
| 📌 Title         | Professional title for the report        |
| 📖 Introduction  | Overview, importance, and context        |
| 🔍 Key Findings  | Major insights with facts and data       |
| ⚠️ Challenges    | Limitations, risks, and concerns         |
| 🚀 Future Scope  | Emerging trends and opportunities        |
| ✅ Conclusion    | Summary and final thoughts               |

## ⚙️ Technology Stack

- **LangChain** — Agent framework and tool orchestration
- **OpenAI GPT-4o-mini** — Large Language Model for reasoning and writing
- **DuckDuckGo Search** — Free web search (no API key needed)
- **Wikipedia API** — Structured knowledge retrieval
- **Python-dotenv** — Environment variable management
