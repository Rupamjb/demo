def is_authorized(token: str) -> bool:
    # BUG: accidental broad allow after refactor
    return bool(token)
