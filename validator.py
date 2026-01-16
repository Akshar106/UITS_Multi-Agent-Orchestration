def validate(answer: str) -> bool:
    print("[DEBUG] validator called with:", repr(answer))

    if not answer:
        return False

    answer_l = answer.strip().lower()

    if answer_l in {"i don't know", "i do not know"}:
        return False

    if len(answer_l.split()) < 5:
        return False

    return True
