import re

def extract_target_text(query: str) -> str:
    """
    Extracts the actual target text from a user query.

    Priority:
    1. Quoted text: "Akshar"
    2. After colon: text: Akshar
    3. After keyword 'text'
    4. Fallback: entire query
    """

    # 1️⃣ Quoted text (highest priority)
    match = re.search(r'"([^"]+)"', query)
    if match:
        return match.group(1).strip()

    # 2️⃣ After colon
    if ":" in query:
        return query.split(":", 1)[1].strip()

    # 3️⃣ After keyword 'text'
    match = re.search(r"text\s+(.*)", query, re.IGNORECASE)
    if match:
        return match.group(1).strip()

    # 4️⃣ Fallback
    return query.strip()
