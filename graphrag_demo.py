"""Minimal knowledge-graph RAG pipeline (GraphRAG).

Run:
    python3 graphrag_demo.py --question "What does pharmacovigilance handle?"
    python3 graphrag_demo.py --llm --question "Summarise AE reporting."

LLM synthesis is optional (google-genai); an offline extractive answer is
always produced so the demo runs without any API key.
"""

import argparse

from graph_data import TRIPLES


def build_graph(triples):
    """Store (subject, predicate, object) triples as adjacency lists."""
    g = {}
    for s, p, o in triples:
        g.setdefault(s.lower(), []).append((p, o))
        g.setdefault(o.lower(), []).append(("is referenced by", s))
    return g


def tokenise(question):
    stop = {"what", "is", "are", "the", "do", "does", "in", "a", "of", "for",
            "how", "about", "summarise", "summarize", "who", "explain", "list"}
    return [w for w in question.lower().split() if w not in stop]


def retrieve(graph, question):
    """Find entities mentioned in the question, then walk the graph
    (2-hop neighbourhood) to collect supporting facts."""
    words = tokenise(question)
    known = [e for e in graph
             if e in question.lower() or any(e == w for w in words)]
    facts, seen = [], set()
    for e in known:
        for hop in [e] + [o for _, o in graph.get(e, [])][:6]:
            for p, o in graph.get(hop, []):
                key = (hop, p, o)
                if key not in seen:
                    seen.add(key)
                    facts.append(f"{hop} --{p}--> {o}")
    return facts


def offline_answer(facts):
    if not facts:
        return "No related facts in the knowledge graph for that question."
    return "Related knowledge-graph facts:\n  - " + "\n  - ".join(facts[:8])


def llm_answer(question, facts):
    try:
        from google import genai

        client = genai.Client()
        resp = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Answer using ONLY these knowledge-graph facts:\n"
                     f"{facts}\n\nQuestion: {question}",
        )
        return resp.text
    except Exception as exc:  # no key/network -> fall back to offline
        return f"[LLM unavailable: {exc}] " + offline_answer(facts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--question", default="What does pharmacovigilance handle?")
    ap.add_argument("--llm", action="store_true")
    ap.add_argument("--dump", action="store_true", help="print full graph")
    args = ap.parse_args()

    graph = build_graph(TRIPLES)
    if args.dump:
        for s in sorted(graph):
            print(f"{s}: {graph[s]}")

    facts = retrieve(graph, args.question)
    answer = llm_answer(args.question, facts) if args.llm else offline_answer(facts)
    print("GraphRAG demo")
    print("Q:", args.question)
    print("A:", answer.replace("\n", "\n   "))


if __name__ == "__main__":
    main()