# AI Marketing Multi-Agent System

An autonomous multi-agent marketing content generation system built with LangGraph and OpenRouter.

The system simulates a collaborative marketing team by coordinating multiple AI agents responsible for content creation, editing, and quality evaluation. Using a feedback loop, the system automatically improves generated content until a target quality threshold is reached.

## Features

* Multi-agent workflow orchestration using LangGraph
* OpenRouter integration for LLM access
* Marketing content generation
* Content editing and optimization
* Automated content scoring and evaluation
* Iterative improvement loop
* Stateful agent communication
* Modular agent architecture

## Architecture

```text
Writer Agent
      ↓
Editor Agent
      ↓
Critic Agent
      ↓
Quality Check
      ↓
 ┌──────────────┐
 │ Score < 8 ? │
 └──────────────┘
      ↓ Yes
Rewrite Loop
      ↓
Writer Agent

      ↓ No
Final Output
```

## Agents

### Writer Agent

Responsible for generating initial marketing content based on a provided topic.

### Editor Agent

Improves readability, engagement, clarity, and marketing effectiveness.

### Critic Agent

Evaluates content quality and assigns a score between 1 and 10.

### Router

Determines whether the content should be rewritten or finalized.

## Tech Stack

* Python
* LangGraph
* OpenRouter
* OpenAI SDK
* FastAPI (planned)
* JSON Memory Store

## Project Structure

```text
ai-marketing-agent/
│
├── agents/
│   ├── writer.py
│   ├── editor.py
│   ├── critic.py
│
├── graph/
│   └── workflow.py
│
├── memory.py
├── llm.py
├── config.py
├── main.py
├── .env
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/msasa-mengtingchung/ai-marketing-agent.git
cd ai-marketing-agent
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key
```

Run the application:

```bash
python main.py
```

## Example Workflow

Input:

```text
AI Marketing Trends 2026
```

Output:

```text
Research → Generate → Edit → Score → Improve → Final Content
```

## Future Enhancements

* FastAPI REST API
* LangSmith tracing
* Vector database memory
* RAG-based research agent
* Social media publishing integration
* Analytics dashboard
* Human-in-the-loop review system

## Learning Outcomes

This project demonstrates:

* Agent orchestration patterns
* LLM workflow design
* State management in AI systems
* Iterative feedback loops
* Prompt engineering
* AI application architecture

## Author

Meng-Ting Chung

MS Applied Security and Analytics
University of Findlay
