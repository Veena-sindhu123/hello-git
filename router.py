# router.py

from agents import light_agent, climate_agent, security_agent, automation_agent

def route_query(query: str):

    q = query.lower()

    # Automation first (important)
    if "good night" in q or "morning" in q:
        return automation_agent(query)

    # Security
    elif "lock" in q or "unlock" in q or "security" in q:
        return security_agent(query)

    # Climate
    elif "temperature" in q or "ac" in q or "heat" in q:
        return climate_agent(query)

    # Lights
    elif "light" in q or "lamp" in q:
        return light_agent(query)

    else:
        return "🏠 Smart Home: I can control lights, temperature, security, and automation."