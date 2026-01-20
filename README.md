# Multi-Agent Research Assistant

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-0.1+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A sophisticated multi-agent AI system that orchestrates specialized agents for research, web search, document analysis, and summarization tasks using LangGraph.

## Features

- **Web Search Agent**: Searches the web using Tavily API for up-to-date information
- **Document Analysis Agent**: Analyzes uploaded documents and extracts key insights
- **Summarization Agent**: Creates concise summaries from multiple sources
- **Research Coordinator**: Orchestrates agents and synthesizes final reports
- **State Management**: Persistent conversation state with LangGraph
- **Streaming Output**: Real-time streaming of agent responses

## Architecture

```
                    ┌─────────────────────────────────────┐
                    │         User Research Query          │
                    └─────────────────┬───────────────────┘
                                      │
                    ┌─────────────────▼───────────────────┐
                    │      Research Coordinator Agent      │
                    │        (Task Planning & Routing)     │
                    └─────────────────┬───────────────────┘
                                      │
          ┌───────────────────────────┼───────────────────────────┐
          │                           │                           │
┌─────────▼─────────┐    ┌───────────▼───────────┐    ┌─────────▼─────────┐
│  Web Search Agent  │    │ Document Analysis     │    │ Summarization     │
│  (Tavily API)      │    │ Agent (RAG)           │    │ Agent             │
└─────────┬─────────┘    └───────────┬───────────┘    └─────────┬─────────┘
          │                           │                           │
          └───────────────────────────┼───────────────────────────┘
                                      │
                    ┌─────────────────▼───────────────────┐
                    │         Synthesis & Report          │
                    │       (Final Research Output)       │
                    └─────────────────────────────────────┘
```

## Installation

### Prerequisites

- Python 3.9 or higher
- OpenAI API key
- Tavily API key (for web search)

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/sunny-chandel/multi-agent-research-assistant.git
cd multi-agent-research-assistant
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env and add your API keys
```

## Usage

### Running the App

```bash
streamlit run app.py
```

### Command Line Interface

```bash
python main.py --query "Research the latest advances in quantum computing"
```

### Python API

```python
from src.orchestrator import ResearchOrchestrator

# Initialize the orchestrator
orchestrator = ResearchOrchestrator()

# Run a research task
result = orchestrator.research("What are the key trends in AI for 2024?")

print(result.summary)
print(result.sources)
```

## Project Structure

```
multi-agent-research-assistant/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── app.py                      # Streamlit web interface
├── main.py                     # CLI interface
└── src/
    ├── __init__.py
    ├── orchestrator.py         # Main research orchestrator
    ├── graph.py                # LangGraph workflow definition
    ├── state.py                # State management
    ├── agents/
    │   ├── __init__.py
    │   ├── base_agent.py       # Base agent class
    │   ├── web_search_agent.py # Web search specialist
    │   ├── document_agent.py   # Document analysis
    │   └── summarizer_agent.py # Summarization
    └── tools/
        ├── __init__.py
        ├── web_search.py       # Tavily search tool
        ├── document_loader.py  # Document processing
        └── text_utils.py       # Text utilities
```

## Agents

### 1. Web Search Agent
Specializes in finding relevant information from the web using Tavily API.

**Capabilities:**
- Real-time web search
- Source credibility assessment
- Fact extraction and verification

### 2. Document Analysis Agent
Analyzes uploaded documents using RAG techniques.

**Capabilities:**
- PDF, DOCX, TXT processing
- Key information extraction
- Question answering over documents

### 3. Summarization Agent
Creates concise, coherent summaries from multiple sources.

**Capabilities:**
- Multi-document summarization
- Key point extraction
- Citation preservation

### 4. Research Coordinator
Orchestrates the entire research workflow.

**Capabilities:**
- Task decomposition
- Agent coordination
- Result synthesis

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key | Required |
| `TAVILY_API_KEY` | Tavily search API key | Required |
| `MODEL_NAME` | LLM model to use | gpt-4 |
| `MAX_SEARCH_RESULTS` | Max web search results | 5 |
| `TEMPERATURE` | LLM temperature | 0.7 |

## Example Output

```
📋 Research Report: AI Trends 2024

📝 Summary:
The AI landscape in 2024 is characterized by...

🔍 Key Findings:
1. Large Language Models continue to evolve...
2. Multimodal AI is becoming mainstream...
3. AI regulation is taking shape globally...

📚 Sources:
- [Source 1] https://example.com/article1
- [Source 2] https://example.com/article2
```

## Tech Stack

- **[LangGraph](https://langchain-ai.github.io/langgraph/)** - Agent orchestration
- **[LangChain](https://langchain.com/)** - LLM framework
- **[Tavily](https://tavily.com/)** - Web search API
- **[OpenAI](https://openai.com/)** - GPT models
- **[Streamlit](https://streamlit.io/)** - Web UI

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
