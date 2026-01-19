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


AGENTS = [
    hr_agent,
    finance_agent,
    tech_agent,
    legal_agent,
    CalculatorAgent(),
    TimeAgent(),
    UnitConverterAgent(),
    PasswordAgent(),
    TextRewriteAgent(),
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

INTENT_KEYWORDS = {
    "TEXT_SUMMARIZER": [
        "summarize", "summary", "shorten", "brief", "tl;dr"
    ],
    "TONE_REWRITER": [
        "rewrite", "rephrase", "make it", "polite", "professional"
    ],
}

for agent in AGENTS:
    print(agent, type(agent))

CONFIDENCE_THRESHOLD = 0.35

def llm_route(query: str, candidate_agents: list[str]) -> str | None:
    """
    Uses LLM to choose the best agent among candidates.
    Returns agent name or None if LLM fails.
    """
    prompt = f"""
User query:
"{query}"

Available agents:
{', '.join(candidate_agents)}

Choose the SINGLE best agent to answer the query.
Return ONLY the agent name.
"""

    response = call_reallm(
        systemPrompt="You are an expert intent router.",
        prompt=prompt
    )

    if not response:
        return None

    return response.strip()


CONFIDENCE_THRESHOLD = 0.35
TOP_K = 3  

def main_agent(query: str) -> dict:
    query_l = query.lower()

    for agent in AGENTS:
        if getattr(agent, "is_intent_agent", False):
            keywords = INTENT_KEYWORDS.get(agent.name, [])
            if any(k in query_l for k in keywords):
                chosen_agent = agent
                routing_method = "intent-override"
                break
    else:
        chosen_agent = None
        
    scores = {agent.name: agent.score(query) for agent in AGENTS}

    ranked_agents = sorted(
        AGENTS,
        key=lambda a: scores[a.name],
        reverse=True
    )

    best_agent = ranked_agents[0]
    best_score = scores[best_agent.name]

    if best_score >= CONFIDENCE_THRESHOLD:
        chosen_agent = best_agent
        routing_method = "embedding"
    else:
        candidates = ranked_agents[:TOP_K]
        candidate_names = [a.name for a in candidates]

        chosen_name = llm_route(query, candidate_names)

        chosen_agent = next(
            (a for a in AGENTS if a.name == chosen_name),
            best_agent  # fallback
        )

        routing_method = "llm"

    try:
        answer = chosen_agent.query(query)
    except Exception as e:
        return {
            "agent": chosen_agent.name,
            "status": "Rejected",
            "response": f"Agent error: {str(e)}",
            "scores": scores,
            "routing": routing_method
        }

    if getattr(chosen_agent, "is_llm_based", False):
        from validator import validate
        if not validate(answer):
            return {
                "agent": chosen_agent.name,
                "status": "Rejected",
                "response": "Response failed validation.",
                "scores": scores,
                "routing": routing_method
            }

    return {
        "agent": chosen_agent.name,
        "status": "Approved",
        "response": answer,
        "scores": scores,
        "routing": routing_method
    }
