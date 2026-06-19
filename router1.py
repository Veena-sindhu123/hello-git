def route(query):
    q = query.lower()

    if any(x in q for x in ["light", "lamp"]):
        return "light"

    if "temperature" in q or "ac" in q:
        return "temp"

    if "door" in q or "lock" in q:
        return "security"

    return "agent"