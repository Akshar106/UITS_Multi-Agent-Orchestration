def validate(answer: str, agent_type: str = "tool") -> bool:
    if not answer:
        return False

    if agent_type == "tool":
        return True

    answer_l = answer.strip().lower()

    if answer_l in {"i don't know", "i do not know"}:
        return False

    return len(answer_l.split()) >= 5
