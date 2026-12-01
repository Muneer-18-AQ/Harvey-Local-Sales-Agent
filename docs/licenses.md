# Licenses and Third-Party Software

This document records the principal project and model licenses. Verify the exact versions and bundled notices before redistributing binaries or model weights.

| Component | License / status | Reference |
|---|---|---|
| Original Sellbird project | AGPL-3.0; see repository LICENSE | https://github.com/ethanplusai/sellbird |
| Qwen3-4B model | Apache-2.0 as identified by the official model page | https://huggingface.co/Qwen/Qwen3-4B |
| all-MiniLM-L6-v2 | Apache-2.0 as identified by its model page | https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2 |
| Sentence Transformers | Apache-2.0 | https://github.com/huggingface/sentence-transformers |
| Ollama software | MIT | https://github.com/ollama/ollama |
| PyTorch | BSD-style project license; bundled components may have additional notices | https://github.com/pytorch/pytorch |
| FastAPI | MIT; verify installed distribution metadata | https://github.com/fastapi/fastapi |
| SQLite | Public domain | https://www.sqlite.org/copyright.html |

## Model and dependency notes
The application uses Ollama to run Qwen3:4B locally and Sentence Transformers to run all-MiniLM-L6-v2 locally. Model weights have their own terms and must be reviewed separately from the software runtime.

Python dependencies may bring transitive packages with separate licenses. Review installed package metadata and preserve applicable copyright and license notices when distributing the project.

This is a technical inventory, not legal advice.
