import re

def extract_search_terms(query: str) -> str:
    """
    Converts a natural language query into search-friendly keywords.
    """

    # Lowercase
    q = query.lower()

    # Remove common filler phrases
    q = re.sub(
        r"(find me|find|search|look up|show me|github|repository|repositories|for)",
        "",
        q
    )

    # Remove punctuation
    q = re.sub(r"[^\w\s]", "", q)

    # Collapse spaces
    q = re.sub(r"\s+", " ", q).strip()

    return q
