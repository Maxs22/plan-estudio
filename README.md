# cobros-assistant

An LLM service that classifies merchant payment queries (chargebacks, settlement delays, POS failures, fees, account issues) and drafts a short reply. Built with Python, FastAPI and the Claude API, with evals from day one.

All data in this repo is synthetic.

## Quickstart

```bash
uv sync
cp .env.example .env   # add your ANTHROPIC_API_KEY
uv run uvicorn cobros_assistant.main:app --reload
# open http://localhost:8000/docs
```

## Checks

```bash
uv run pytest          # fast tests, no API calls
uv run ruff check .    # lint
uv run mypy src        # types
uv run python evals/run_evals.py   # evals, calls the API
```

## Progress log

| Week | What I added | Category accuracy | Urgency accuracy | Notes |
| --- | --- | --- | --- | --- |
| 1 | FastAPI service, structured output, 20 cases | | | |

## Roadmap

1. Weeks 1-3: Python service with structured output
2. Weeks 4-6: eval suite in CI, LLM-as-judge calibrated against human labels, tracing with Langfuse
3. Weeks 7-9: RAG over a knowledge base, agent with human approval, MCP
4. Weeks 10-12: deployment, UI, case study
