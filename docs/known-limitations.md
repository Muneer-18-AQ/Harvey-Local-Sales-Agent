# Known Limitations

- Local model generation can be slow on laptops. The offline acceptance test took a substantial amount of time on the development machine.
- Small local models can occasionally return malformed JSON or inconsistent fields. Review generated output and retry when needed.
- Generated business profiles and ICPs are suggestions. Validate them against actual company information.
- Prospect research only analyzes evidence supplied to the local workflow. It does not guarantee live web discovery or enrichment.
- Empty evidence correctly results in missing-information fields rather than verified prospect facts.
- Semantic search currently ranks the documents supplied to its endpoint; it is not a complete persistent vector database.
- Prospect scoring uses deterministic ICP-fit signals and available observations. It is not a prediction of purchase probability.
- Personalized outreach is a draft. Human review is required before any external use.
- The sample AI Customer Support Assistant profile is demonstration data, not a verified NovaTech product.
- Hardware model recommendations are approximate and depend on context length, quantization, available memory and Ollama compatibility.
