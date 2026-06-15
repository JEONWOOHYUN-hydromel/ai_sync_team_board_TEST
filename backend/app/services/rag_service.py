def answer_from_project_docs(question: str) -> dict:
    # TODO: Connect embeddings and vector search over README, TODO, docs, and code comments.
    hints = []
    lowered = question.lower()

    if "expense" in lowered or "식비" in question:
        hints.append("expenses/statistics is still marked as TODO")
    if "rag" in lowered or "문서" in question:
        hints.append("RAG embedding connection is not implemented")
    if "order" in lowered or "주문" in question:
        hints.append("group order join validation is pending")

    return {
        "answer": "This is a mock RAG response. Real document retrieval is planned for a later sprint.",
        "question": question,
        "matched_hints": hints,
        "sources": ["README.md", "TODO.md", "docs/rag-test-scenarios.md"],
    }
