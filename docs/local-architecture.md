# Local Architecture

## Overview
Harvey Local Sales Agent extends Sellbird with local AI inference and multi-product sales intelligence.

## Components
- Python application and FastAPI dashboard.
- Ollama running locally at 127.0.0.1:11434.
- Qwen3:4B for language-model workflows.
- SQLite for local application state.
- Sentence Transformers with all-MiniLM-L6-v2 for local embeddings.
- Existing HTML, CSS and JavaScript dashboard.

## Workflow design
The eight workflows are business profile generation, product ICP generation, local prospect research, buying-signal classification, problem statement generation, personalized email drafting, prospect scoring and reply classification.

Prospect research uses supplied local evidence. Prospect scoring is deterministic. Email generation creates drafts and does not send messages.

## Local-only inference
The configured inference provider is Ollama. Workflow code rejects non-Ollama providers. If Ollama is unavailable, the application reports an error rather than silently falling back to a hosted LLM.

## API
The dashboard exposes hardware reporting, product profile switching, local semantic search and local workflow endpoints. Dashboard API access requires authentication.

## Data flow
User input or locally supplied evidence is passed to a workflow. AI workflows call the local Ollama service. Embedding search uses the locally cached embedding model. Results are returned to the dashboard.

## Hardware tested
Development and testing: Apple Silicon MacBook Air, 16 GB unified memory, 8 logical CPU cores. Hardware recommendations are estimates, not performance guarantees.
