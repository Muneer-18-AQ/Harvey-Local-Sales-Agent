# Offline Acceptance Test

## Purpose
Verify that all eight sales-intelligence workflows run after model and dependency installation without an internet connection.

## Preparation
1. Install Python dependencies.
2. Install and start Ollama.
3. Download qwen3:4b.
4. Download sentence-transformers/all-MiniLM-L6-v2.
5. Run the application once while online so required assets are cached.

## Run
Disconnect Wi-Fi and run:

    python scripts/offline_acceptance.py

## Recorded result
The completed test reported:
- 8 of 8 workflows passed.
- Inference provider: Ollama.
- Model: qwen3:4b.
- Internet required during test: false.
- External AI API used: false.
- Email sent: false.

The report is saved at reports/offline_acceptance.json.

Local embedding generation and semantic search were also tested with Wi-Fi disabled.

## Important
This test validates the eight workflow functions with synthetic/local test inputs. It does not prove that fresh public prospect research can be collected offline. Public research requires data to have been collected and stored beforehand.
