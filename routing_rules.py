import re

# ---------------- RULE DEFINITIONS ----------------

RULES = {
    # ---------------- TEXT COUNTS ----------------
    "WORD_COUNT": [
        "how many words", "word count", "count words"
    ],
    "UNIQUE_WORD_COUNT": [
        "unique words", "distinct words", "different words"
    ],
    "CHARACTER_COUNT": [
        "character count", "how many characters", "characters including spaces"
    ],
    "STRING_LENGTH": [
        "string length", "length of this string"
    ],
    "SENTENCE_COUNT": [
        "how many sentences", "sentence count"
    ],
    "DIGIT_COUNT": [
        "digit count", "how many digits", "numeric characters"
    ],
    "SYMBOL_COUNT": [
        "symbol count", "special characters", "punctuation count"
    ],
    "WHITESPACE_COUNT": [
        "whitespace count", "how many spaces", "spaces count"
    ],

    # ---------------- LETTER ANALYSIS ----------------
    "VOWEL_CONSONANT_COUNT": [
        "vowels and consonants", "count vowels", "count consonants"
    ],

    # ---------------- STRING OPS ----------------
    "STRING_REVERSE": [
        "reverse", "backwards"
    ],

    # ---------------- NUMERIC ----------------
    "NUMERIC_MAX": [
        "maximum", "max", "largest", "highest", "biggest"
    ],

    # ---------------- DATE ----------------
    "AGE": [
        "how old", "born", "birth year", "turn"
    ],

    # ---------------- SEARCH (MCP) ----------------
    "GOOGLE_SEARCH": [
        "what is",
        "what are",
        "explain",
        "search the web",
        "find online"
    ],

    "GITHUB_SEARCH": [
        "github repo",
        "github repository",
        "open source project",
        "find github"
    ]
}


# ---------------- ROUTING FUNCTION ----------------

def rule_based_tool_match(query: str, agents: list):
    q = query.lower()

    for agent in agents:
        # IMPORTANT: allow both tool + mcp
        if agent.agent_type not in {"tool", "mcp"}:
            continue

        for phrase in RULES.get(agent.name, []):
            # Word-boundary safe regex match
            pattern = r"\b" + re.escape(phrase) + r"\b"
            if re.search(pattern, q):
                return agent

    return None
