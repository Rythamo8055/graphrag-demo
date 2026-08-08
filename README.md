# GraphRAG Demo — knowledge-graph question answering

Minimal GraphRAG pipeline for the "AI Research Engineer (Agentic AI, LLMs &
Knowledge Graphs)" resume claim. Pipeline:

1. **KG build** — load entity-relation triples from `graph.csv` into an in-memory graph.
2. **Retrieval** — given a question, find the entities it mentions and walk the
   graph to collect connected facts (2-hop neighborhood).
3. **Generation** — optional LLM synthesis (`google-genai`, Gemini) or a
   deterministic offline fallback so it runs anywhere.

## Run

```bash
pip install google-genai   # optional — only for LLM synthesis
python3 graphrag_demo.py  --question "What does HealthMetro build?"
python3 graphrag_demo.py --question "Who founded HealthMetro?" --server-mode
```

## Files

- `graphrag_demo.py` — build KG, retrieve, answer
- `graph_data.py` — sample triples (pharmacovigilance flavoured)
- `requirements.txt` — `google-genai` (optional)

## Notes

This is a deliberately small, dependency-light demo: one file of core logic.
Swap `graph_data.py` for a real corpus (e.g., drug-safety bulletins) and plug
any LLM backend to scale it up.