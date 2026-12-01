# Harvey Local Sales Agent

A local-first, multi-product AI sales intelligence agent built by extending the open-source Sellbird project.

## Technology stack

- Python and FastAPI
- Ollama for local LLM inference
- Qwen3:4B for AI workflows
- SQLite for local data
- Sentence Transformers for semantic embeddings
- all-MiniLM-L6-v2 for local semantic search
- Existing Sellbird HTML, CSS and JavaScript dashboard

## Features

1. Business profile generation
2. Product-specific ideal customer profile (ICP)
3. Local prospect research
4. Buying-signal classification
5. Problem statement generation
6. Personalized email drafting
7. Deterministic prospect scoring
8. Reply classification
9. Multi-product profile switching
10. Hardware detection and model recommendations
11. Offline semantic search
12. Offline acceptance testing

## Installation

Requirements: Python 3.11+, Ollama, and sufficient RAM and storage for local models.

Install the project:

    git clone https://github.com/Muneer-18-AQ/Harvey-Local-Sales-Agent.git
    cd Harvey-Local-Sales-Agent
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e .

Install Ollama from https://ollama.com/ and download the model:

    ollama pull qwen3:4b

Run setup:

    sellbird setup

Start the dashboard:

    sellbird dashboard

Open the local URL displayed in the terminal, normally http://127.0.0.1:5555.

Navigate to Set up, then Local AI workbench.

## Local AI architecture

All LLM inference is configured to use Ollama locally with Qwen3:4B. The application does not require a paid LLM inference API.

The eight workflows use local model inference where appropriate. Prospect scoring is deterministic. Semantic search uses locally installed Sentence Transformers embeddings.

The application is designed to fail clearly if local inference is unavailable rather than silently switching to a cloud model.

## Multi-product support

The application supports separate product profiles and ICP settings. The active product can be changed from the dashboard.

The repository includes a NovaTech AI Sales Automation Platform profile and a sample AI Customer Support Assistant profile. The latter is demonstration data.

## Offline acceptance test

After downloading the models and dependencies, disconnect the internet and run:

    python scripts/offline_acceptance.py

The test exercises all eight workflows and saves its report to reports/offline_acceptance.json.

Recorded result: 8/8 workflows passed with no internet connection, no external AI API use, and no email sent.

The local embedding model was also tested offline.

## Hardware

Development and testing were performed on a MacBook Air with Apple Silicon, 16 GB RAM and 8 logical CPU cores.

The hardware endpoint reports operating system, architecture, CPU cores, RAM, GPU information and approximate model recommendations.

## API endpoints

- GET /api/hardware
- GET /api/products
- POST /api/products/active
- POST /api/local-search
- POST /api/local-workflows/{workflow}

Dashboard API requests require local authentication.

## Privacy and safety

- Local Ollama inference.
- No required paid LLM API.
- Prospect research analyzes supplied local evidence.
- Personalized emails are drafts only.
- No email is sent by the offline acceptance test.
- Dashboard authentication tokens must remain private.
- Generated claims and outreach drafts require human review.

## Cost and limitations

There is no required per-token LLM API charge. Users are responsible for hardware, electricity, storage, initial model downloads and applicable software/model license terms.

Local generation can be slower than hosted inference. Small models may occasionally return malformed JSON. Prospect research depends on locally supplied evidence. Generated business claims must be verified.

## Documentation

See docs/local-architecture.md, docs/offline-test.md, docs/demo-script.md, docs/licenses.md and docs/known-limitations.md.

## Original project

This project extends https://github.com/ethanplusai/sellbird.

The original project is licensed under AGPL-3.0. See the LICENSE file.
