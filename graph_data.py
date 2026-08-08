"""Sample knowledge-graph triples: life-science / pharmacovigilance flavoured
so the demo domain matches the Quickhyre AI internship JD."""

TRIPLES = [
    ("pharmacovigilance", "handles", "adverse event reporting"),
    ("adverse event reporting", "collects", "patient safety data"),
    ("adverse event reporting", "uses", "signal detection"),
    ("signal detection", "relies on", "knowledge graphs"),
    ("knowledge graphs", "power", "GraphRAG pipelines"),
    ("GraphRAG", "combines", "knowledge graphs"),
    ("GraphRAG", "combines", "retrieval-augmented generation"),
    ("retrieval-augmented generation", "uses", "LLMs"),
    ("LLMs", "support", "medical writing"),
    ("medical writing", "feeds", "drug safety workflows"),
    ("drug safety workflows", "are automated by", "agentic AI systems"),
    ("agentic AI", "coordinates", "multi-agent systems"),
    ("multi-agent systems", "reason over", "knowledge graphs"),
    ("regulatory writing", "is a front", "medical writing"),
    ("drug labels", "are generated from", "regulatory writing"),
    ("pharmacovigilance", "supports", "drug safety"),
    ("drug safety", "protects", "patient populations"),
]