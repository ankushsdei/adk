# CBSE Learning Assistant

A Google Agent Development Kit (ADK) application with a coordinator agent with subject specialists:

- **Maths** — step-by-step explanations and problem solving
- **Science / EVS** — age-appropriate explanations with familiar examples
- **Social Studies** — history, geography, civics, and related topics

## How it works

The root agent routes subject questions to the relevant specialist. For
questions spanning subjects, it is instructed to consult the relevant
specialists and combine their explanations. This routing is model-driven, so
the coordinator may occasionally choose the wrong specialist.

The specialists use their model's knowledge and ask for lesson text when a
question depends on a specific textbook passage. The application does **not**
currently include school authentication, document ingestion, or retrieval-
augmented generation (RAG).

## Run locally

Use a Python version supported by Google ADK. From the project root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install google-adk
```

Configure Google model access in `my_agent/.env` (or through your environment).
For the Gemini Developer API, set `GOOGLE_API_KEY` and
`GOOGLE_GENAI_USE_VERTEXAI=FALSE`. Do not commit API keys or other credentials.

Start an interactive session:

```bash
adk run my_agent
```

Send a single query:

```bash
adk run my_agent "Can you explain equivalent fractions?"
```

Alternatively, start the ADK web interface:

```bash
adk web
```

## Project layout

```text
my_agent/
  agent.py       Root coordinator agent
  subjects.py    Maths, Science, and Social Studies specialists
```

## Multi-tenant RAG status

Multi-school tenancy and school-isolated RAG are **planned, not implemented**.
Before using this application with multiple schools, it needs authenticated
tenant resolution, school-scoped document ingestion and retrieval, isolated
sessions, and tests proving that one school's users cannot access another
school's materials.

## Known inconsistency

The root agent's description currently mentions Class 10, while its
instructions and all three subject specialists target Class 5. The intended
scope is Class 5; align the root description before relying on it for agent
discovery or documentation.
