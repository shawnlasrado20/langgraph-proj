# LangGraph Content Moderator

A FastAPI application that uses LangGraph and OpenAI to classify and moderate text content. The service categorizes input as **spam**, **toxic**, **off-topic**, or **clean** using a stateful graph-based workflow.

## How It Works

```
Input Text → GPT-4o-mini classifies → Route to category node → Return verdict
```

The LangGraph state machine:
1. **start_node** — sends text to GPT-4o-mini for classification
2. **Conditional routing** — routes to the appropriate handler based on classification
3. **Category nodes** (spam / toxic / off-topic / clean) — return a message and approval status

## Setup

```bash
cd langgraph-app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Add your OpenAI key to `.env`:

```
OPENAI_API_KEY=sk-...
```

## Run

```bash
uvicorn app.main:app --reload
```

## API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/` | Health check |
| POST | `/api/v1/moderate` | Moderate text content |

### Example

```bash
curl -X POST http://localhost:8000/api/v1/moderate \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello, this is a normal message."}'
```

Response:

```json
{
  "text": "Hello, this is a normal message.",
  "classification": "clean",
  "message": "This content is clean",
  "approved": true
}
```

## Tech Stack

- **FastAPI** — web framework
- **LangGraph** — stateful agent orchestration
- **LangChain + OpenAI** — LLM integration
- **Pydantic** — request/response validation
