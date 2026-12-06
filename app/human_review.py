def check_human_review(query: str) -> dict:
    sensitive_keywords = ["loan", "credit", "financial decision", "approve", "reject", "bankruptcy"]
    query_lower = query.lower()
    for word in sensitive_keywords:
        if word in query_lower:
            return {
                "status": "PENDING_REVIEW",
                "message": "This request requires human review."
            }
    return {"status": "AI_PROCESSED", "message": "Processed by AI"}