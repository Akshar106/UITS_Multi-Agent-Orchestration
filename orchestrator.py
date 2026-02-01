from agents.hr_agent import hr_agent
from agents.finance_agent import finance_agent
from agents.tech_agent import tech_agent
from agents.legal_agent import legal_agent
from agents.calculator_agent import CalculatorAgent
from agents.time_agent import TimeAgent
from agents.unit_converter_agent import UnitConverterAgent
from agents.password_agent import PasswordAgent
from agents.text_rewrite_agent import TextRewriteAgent
from validator import validate
from agents.sort_agent import sort_agent
from agents.age_agent import age_agent
from agents.uuid_agent import uuid_agent
from agents.hash_agent import hash_agent
from agents.json_agent import json_agent
from agents.number_fact_agent import number_fact_agent
from agents.regex_agent import regex_agent
from agents.text_summarizer_agent import text_summarizer_agent
from agents.language_detector_agent import language_detector_agent
from agents.logic_reasoning_agent import logic_reasoning_agent
from agents.tone_rewriter_agent import tone_rewriter_agent
from agents.list_extractor_agent import list_extractor_agent
from llm_client import call_reallm
from agents.word_count_agent import word_count_agent
from agents.unique_word_count_agent import unique_word_count_agent
from agents.character_count_agent import character_count_agent
from agents.string_length_agent import string_length_agent
from agents.sentence_count_agent import sentence_count_agent
from agents.vowel_consonant_count_agent import vowel_consonant_count_agent
from agents.letter_frequency_agent import letter_frequency_agent
from agents.digit_count_agent import digit_count_agent
from agents.symbol_count_agent import symbol_count_agent
from agents.whitespace_count_agent import whitespace_count_agent
from agents.uppercase_ratio_agent import uppercase_ratio_agent
from agents.lowercase_ratio_agent import lowercase_ratio_agent
from agents.string_reverse_agent import string_reverse_agent
from agents.string_repeat_agent import string_repeat_agent
from agents.string_truncate_agent import string_truncate_agent
from agents.string_padding_agent import string_padding_agent
from agents.case_converter_agent import case_converter_agent
from agents.whitespace_normalizer_agent import whitespace_normalizer_agent
from agents.string_contains_agent import string_contains_agent
from agents.string_index_agent import string_index_agent
from agents.string_startswith_agent import string_startswith_agent
from agents.string_endswith_agent import string_endswith_agent
#from agents.prefix_suffix_check_agent import string_prefix_suffix_agent
from agents.palindrome_agent import palindrome_agent
from agents.anagram_agent import anagram_agent
from agents.password_agent import password_agent
from agents.email_validator_agent import gmail_validator_agent
from agents.url_validator_agent import url_validator_agent
from agents.ip_validator_agent import ip_validator_agent
from agents.uuid_validator_agent import uuid_validator_agent
from agents.hex_color_agent import hex_color_agent
from agents.base64_encode_agent import base64_encode_agent
from agents.base64_decode_agent import base64_decode_agent
from agents.binary_decimal_agent import binary_decimal_agent
from agents.roman_numeral_agent import roman_numeral_agent
from agents.string_ascii_sum_agent import string_ascii_sum_agent
#from agents.currency_formatter_agent import currency_formatter_agent
from agents.file_size_formatter_agent import file_size_formatter_agent
from agents.json_pretty_agent import json_pretty_agent
from agents.timestamp_converter_agent import timestamp_converter_agent
from agents.age_agent import age_agent
from agents.calculator_agent import calculator_agent
#from agents.percentage_agent import percentage_agent
from agents.percentage_difference_agent import percentage_difference_agent
from agents.percentage_of_total_agent import percentage_of_total_agent
from agents.numeric_sum_agent import numeric_sum_agent
from agents.numeric_product_agent import numeric_product_agent
from agents.numeric_average_agent import numeric_average_agent
from agents.numeric_median_agent import numeric_median_agent
from agents.numeric_mode_agent import numeric_mode_agent
from agents.numeric_min_agent import numeric_min_agent
from agents.numeric_max_agent import numeric_max_agent
#from agents.numeric_count_agent import numeric_count_agent
from agents.numeric_range_width_agent import numeric_range_width_agent
from agents.numeric_comparison_agent import numeric_comparison_agent
from agents.numeric_sign_agent import numeric_sign_agent
from agents.even_odd_agent import even_odd_agent
from agents.prime_number_agent import prime_number_agent
from agents.leap_year_agent import leap_year_agent
#from agents.random_number_agent import random_number_agent
from routing_rules import rule_based_tool_match
from llm_client import call_reallm
from validator import validate


AGENTS = [
    hr_agent,
    finance_agent,
    tech_agent,
    legal_agent,
    age_agent,
    calculator_agent,
    #percentage_agent,
    percentage_difference_agent,
    percentage_of_total_agent,
    numeric_sum_agent,
    numeric_product_agent,
    numeric_average_agent,
    numeric_median_agent,
    numeric_mode_agent,
    numeric_min_agent,
    numeric_max_agent,
    #numeric_count_agent,
    numeric_range_width_agent,
    numeric_comparison_agent,
    numeric_sign_agent,
    even_odd_agent,
    prime_number_agent,
    leap_year_agent,
    #random_number_agent,

    word_count_agent,
    unique_word_count_agent,
    character_count_agent,
    string_length_agent,
    sentence_count_agent,
    vowel_consonant_count_agent,
    letter_frequency_agent,
    digit_count_agent,
    symbol_count_agent,
    whitespace_count_agent,
    uppercase_ratio_agent,
    lowercase_ratio_agent,

    string_reverse_agent,
    string_repeat_agent,
    string_truncate_agent,
    string_padding_agent,
    case_converter_agent,
    whitespace_normalizer_agent,

    string_contains_agent,
    string_index_agent,
    string_startswith_agent,
    string_endswith_agent,
 #   string_prefix_suffix_agent,
    palindrome_agent,
    anagram_agent,

    password_agent,
    gmail_validator_agent,
    url_validator_agent,
    ip_validator_agent,
    uuid_validator_agent,
    hex_color_agent,

    base64_encode_agent,
    base64_decode_agent,
    binary_decimal_agent,
    roman_numeral_agent,
    string_ascii_sum_agent,

  #  currency_formatter_agent,
    file_size_formatter_agent,
    json_pretty_agent,

    timestamp_converter_agent,
    sort_agent,
    age_agent,
    uuid_agent,
    hash_agent,
    json_agent,
    number_fact_agent,
    regex_agent,
    text_summarizer_agent,
    language_detector_agent,
    logic_reasoning_agent,
    tone_rewriter_agent,
    list_extractor_agent,
]

AGENTS = list({a.name: a for a in AGENTS}.values())

CONFIDENCE_THRESHOLD = 0.70
TOP_K = 5

def llm_route(query: str, candidate_agents: list[str]) -> str | None:
    prompt = f"""
User query:
"{query}"

Available agents:
{', '.join(candidate_agents)}

Rules:
- Choose EXACTLY ONE agent from the list
- Do NOT invent names
- Prefer the most specific agent

Return ONLY the agent name.
"""
    return call_reallm(
        systemPrompt="You are an expert intent router.",
        prompt=prompt
    )

def main_agent(query: str) -> dict:
    # HARD RULES (tool agents)
    tool_agent = rule_based_tool_match(query, AGENTS)
    if tool_agent:
        return {
            "agent": tool_agent.name,
            "status": "Approved",
            "response": tool_agent.query(query),
            "routing": "rule-based",
            "scores": {}
        }

    # EMBEDDING ROUTING (NON-TOOLS ONLY)
    candidates = [
        a for a in AGENTS
        if a.agent_type in {"rag", "llm"}
    ]

    scores = {a.name: a.score(query) for a in candidates}
    ranked = sorted(candidates, key=lambda a: scores[a.name], reverse=True)

    best = ranked[0]
    best_score = scores[best.name]

    # LLM 
    if not candidates:
        return {
            "agent": "REJECT",
            "status": "Rejected",
            "response": "No suitable agent found.",
            "routing": "reject",
            "scores": {}
        }

    if best_score < CONFIDENCE_THRESHOLD:
        top_candidates = ranked[:TOP_K]
        chosen_name = llm_route(query, [a.name for a in top_candidates])
        chosen = next(
            (a for a in top_candidates if a.name == chosen_name),
            None
        )
        if not chosen:
            return {
                "agent": "REJECT",
                "status": "Rejected",
                "response": "I'm not confident enough to answer this request.",
                "routing": "reject",
                "scores": {}
            }
        chosen_agent = chosen
        routing = "llm-arbitration"
    else:
        chosen_agent = best
        routing = "embedding"

    # 4️⃣ EXECUTION
    answer = chosen_agent.query(query)

    if chosen_agent.is_llm_based:
        if not validate(answer, agent_type="llm"):
            return {
                "agent": chosen_agent.name,
                "status": "Rejected",
                "response": "Response failed validation.",
                "routing": routing,
                "scores": {}
            }

    return {
        "agent": chosen_agent.name,
        "status": "Approved",
        "response": answer,
        "routing": routing,
        "scores": scores
    }
