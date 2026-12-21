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
| 1 | FastAPI service, structured output, 30 cases (q28-q30 are deliberately ambiguous), length validation tests | pending | pending | Run `evals/run_evals.py` with your API key to fill in |

## Study plan

Weekly checklists (in Spanish) live in `docs/`:

| Week | Topic |
| --- | --- |
| [1](docs/semana-1.md) | Python from JS/TS |
| [2](docs/semana-2.md) | FastAPI and Pydantic |
| [3](docs/semana-3.md) | Claude API in depth |
| [4](docs/semana-4.md) | Error analysis |
| [5](docs/semana-5.md) | Graders and LLM-as-judge |
| [6](docs/semana-6.md) | Evals in CI and observability |
| [7](docs/semana-7.md) | RAG |
| [8](docs/semana-8.md) | Agent with human approval |
| [9](docs/semana-9.md) | MCP in Python |
| [10](docs/semana-10.md) | Deployment and security |
| [11](docs/semana-11.md) | UI and real users |
| [12](docs/semana-12.md) | Case study and applications |

Python guide for TypeScript developers: [docs/python-para-devs-ts.md](docs/python-para-devs-ts.md).

## Roadmap

1. Weeks 1-3: Python service with structured output
2. Weeks 4-6: eval suite in CI, LLM-as-judge calibrated against human labels, tracing with Langfuse
3. Weeks 7-9: RAG over a knowledge base, agent with human approval, MCP
4. Weeks 10-12: deployment, UI, case study
