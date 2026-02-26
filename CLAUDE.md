# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an intelligent search agent built with LangChain and LangGraph. It uses ByteDance's Doubao large language model and Tavily Search API to answer questions through web search.

## Key Commands

| Command | Description |
|---------|-------------|
| `make install` | Install dependencies using UV |
| `uv sync` | Alternative to `make install` |
| `make dev` | Start LangGraph development server |

## Architecture

### Directory Structure
```
src/my_agent/
├── agents/
│   └── search_agent.py    # Main agent graph definition
├── model/
│   └── chat_model.py       # Doubao LLM configuration
└── tools/
    └── search_tool.py      # Tavily search tool
```

### Key Components

1. **Chat Model** (`src/my_agent/model/chat_model.py`): Configures Doubao LLM via OpenAI-compatible API endpoint at `https://ark.cn-beijing.volces.com/api/v3` using model `doubao-seed-1-8-251228`.

2. **Search Tool** (`src/my_agent/tools/search_tool.py`): Wraps Tavily Search API as a LangChain tool, returning up to 5 results per query.

3. **Search Agent** (`src/my_agent/agents/search_agent.py`): Creates the agent using `create_agent()` with the Doubao model and search tool.

### Configuration

- **langgraph.json**: Defines the graph entry point `search_agent: my_agent.agents.search_agent:search_agent`
- **pyproject.toml**: Project dependencies including langchain, langgraph, tavily-python
- **.env**: Required environment variables: `TAVILY_API_KEY`, `DOUBAO_API_KEY`

## Development Workflow

1. Install dependencies with `make install`
2. Copy `.env.example` to `.env` and configure API keys
3. Start dev server with `make dev`
