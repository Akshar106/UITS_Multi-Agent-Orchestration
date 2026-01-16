from agents.hr_agent import hr_agent
from agents.finance_agent import finance_agent
from agents.tech_agent import tech_agent
from agents.legal_agent import legal_agent
from validator import validate

AGENTS = [
    hr_agent,
    finance_agent,
    tech_agent,
    legal_agent
]

CONFIDENCE_THRESHOLD = 0.35

def main_agent(query: str) -> dict:
    scores = {agent.name: agent.score(query) for agent in AGENTS}

    best_agent = max(AGENTS, key=lambda a: scores[a.name])
    best_score = scores[best_agent.name]

    if best_score < CONFIDENCE_THRESHOLD:
        return {
            "agent": "MAIN",
            "status": "Rejected",
            "response": "No agent has sufficient relevant context.",
            "scores": scores
        }

    answer = best_agent.query(query)

    if answer is None:
        return {
            "agent": best_agent.name,
            "status": "Rejected",
            "response": "LLM returned no response.",
            "scores": scores
        }

    answer = answer.strip()

    if not validate(answer):
        return {
            "agent": best_agent.name,
            "status": "Rejected",
            "response": "Response failed validation.",
            "scores": scores
        }

    return {
        "agent": best_agent.name,
        "status": "Approved",
        "response": answer,
        "scores": scores
    }