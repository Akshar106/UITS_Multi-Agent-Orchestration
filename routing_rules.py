def rule_based_tool_match(query: str, agents: list):
    q = query.lower()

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
        "LETTER_FREQUENCY": [
            "letter frequency", "frequency of letters", "letter distribution"
        ],
        "UPPERCASE_RATIO": [
            "uppercase ratio", "capital letters", "uppercase percentage"
        ],
        "LOWERCASE_RATIO": [
            "lowercase ratio", "lowercase percentage"
        ],

        # ---------------- STRING OPERATIONS ----------------
        "STRING_REVERSE": [
            "reverse", "backwards", "reverse the string"
        ],
        "STRING_REPEAT": [
            "repeat", "duplicate", "repeat this"
        ],
        "STRING_TRUNCATE": [
            "truncate", "shorten to", "cut to"
        ],
        "STRING_PADDING": [
            "pad", "padding", "fixed width"
        ],
        "STRING_CONTAINS": [
            "contain", "contains", "does this have"
        ],
        "STRING_STARTS_WITH": [
            "starts with", "begin with"
        ],
        "STRING_ENDS_WITH": [
            "ends with", "ends in"
        ],
        "STRING_INDEX": [
            "index of", "position of", "where is"
        ],
        "WHITESPACE_NORMALIZER": [
            "normalize whitespace", "remove extra spaces"
        ],
        "CASE_CONVERTER": [
            "uppercase", "lowercase", "title case"
        ],
        "PALINDROME": [
            "palindrome"
        ],
        "ANAGRAM": [
            "anagram"
        ],
        "STRING_ASCII_SUM": [
            "ascii sum", "ascii value"
        ],

        # ---------------- NUMERIC OPERATIONS ----------------
        "NUMERIC_SUM": [
            "sum", "add", "total"
        ],
        "NUMERIC_PRODUCT": [
            "multiply", "product"
        ],
        "NUMERIC_AVERAGE": [
            "average", "mean"
        ],
        "NUMERIC_MEDIAN": [
            "median"
        ],
        "NUMERIC_MODE": [
            "mode"
        ],
        "NUMERIC_MAX": [
            "maximum", "max", "largest", "highest", "biggest"
        ],
        "NUMERIC_MIN": [
            "minimum", "min", "smallest", "lowest"
        ],
        "NUMERIC_RANGE_WIDTH": [
            "range width", "difference between max and min", "spread of numbers"
        ],
        "NUMERIC_COMPARISON": [
            "which is greater", "which is larger", "compare"
        ],
        "NUMERIC_SIGN": [
            "positive or negative", "number sign"
        ],
        "EVEN_ODD": [
            "even or odd", "odd or even"
        ],
        "PRIME_CHECK": [
            "prime number", "is prime"
        ],
        "LEAP_YEAR": [
            "leap year"
        ],
        "NUMBER_RANGE_CHECKER": [
            "between", "in range"
        ],

        # ---------------- DATE / TIME ----------------
        "AGE": [
            "born", "how old", "age", "turn"
        ],
        "TIMESTAMP_CONVERTER": [
            "timestamp", "epoch"
        ],

        # ---------------- ENCODING / CONVERSION ----------------
        "BASE64_ENCODE": [
            "base64 encode"
        ],
        "BASE64_DECODE": [
            "base64 decode"
        ],
        "BINARY_TO_DECIMAL": [
            "binary to decimal", "convert binary"
        ],
        "ROMAN_NUMERAL": [
            "roman numeral"
        ],

        # ---------------- VALIDATION ----------------
        "EMAIL_VALIDATOR": [
            "email address", "valid email"
        ],
        "GMAIL_VALIDATOR": [
            "gmail", "@gmail.com"
        ],
        "URL_VALIDATOR": [
            "url", "website link"
        ],
        "IP_VALIDATOR": [
            "ip address"
        ],
        "UUID_VALIDATOR": [
            "uuid"
        ],
        "HEX_COLOR": [
            "hex color", "color code"
        ],

        # ---------------- FILE / FORMAT ----------------
        "FILE_SIZE_FORMATTER": [
            "file size", "bytes", "kb", "mb", "gb"
        ],
        "JSON_PRETTY": [
            "pretty json", "format json", "beautify json"
        ],

        # ---------------- MISC ----------------
        "SORT": [
            "sort", "order"
        ],
        "REGEX": [
            "regex", "regular expression"
        ],
    }

    for agent in agents:
        if agent.agent_type != "tool":
            continue

        for phrase in RULES.get(agent.name, []):
            if phrase in q:
                return agent

    return None
