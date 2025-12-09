# Research Agent

A minimal Python research agent that uses web search to answer questions and generate structured reports.

## Features

- Simple CLI interface
- Web search using DuckDuckGo (no API key required)
- Maximum 3 tool calls per run
- Structured Markdown output with Summary, Key Points, Risks, and Sources

## Setup

### Prerequisites

- Python 3.10 or higher

### Installation

1. Clone or download this project

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Copy the environment file:
```bash
cp .env.example .env
```

## Usage

Run the agent with a question:

```bash
python agent.py "your question here"
```

### Examples

```bash
python agent.py "What is quantum computing?"

python agent.py "How does blockchain technology work?"

python agent.py "What are the benefits of electric vehicles?"
```

## Output Format

The agent generates a Markdown report with these sections:

- **Summary**: Overview based on search results
- **Key Points**: Main findings extracted from sources
- **Risks & Considerations**: Potential challenges or concerns
- **Sources**: List of URLs with citations

## How It Works

1. Takes your question as input
2. Performs up to 3 web searches:
   - Initial search for the question
   - Follow-up search for explanations
   - Risk/concern-focused search
3. Aggregates results and generates a structured report

## Limitations

- Maximum 3 search queries per run (hard limit)
- Results quality depends on DuckDuckGo search availability
- No conversation history or follow-up questions
- Basic text extraction (no deep analysis)

## Code Structure

The entire agent is ~150 lines of Python in `agent.py`:
- `web_search()`: DuckDuckGo search wrapper
- `research_agent()`: Main agent logic with 3-call limit
- `generate_report()`: Markdown report generator
- `main()`: CLI entry point

## License

MIT
