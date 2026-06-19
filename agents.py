# agents.py

from home_state import home_state

# ---------------- LIGHT AGENT ----------------
def light_agent(query):
    q = query.lower()

    if "on" in q:
        if "bedroom" in q:
            home_state["lights"]["bedroom"] = "ON"
            return "💡 Bedroom light turned ON"
        elif "living" in q:
            home_state["lights"]["living_room"] = "ON"
            return "💡 Living room light turned ON"
        else:
            return "💡 Please specify room (bedroom/living room)"

    elif "off" in q:
        if "bedroom" in q:
            home_state["lights"]["bedroom"] = "OFF"
            return "💡 Bedroom light turned OFF"
        elif "living" in q:
            home_state["lights"]["living_room"] = "OFF"
            return "💡 Living room light turned OFF"
        else:
            return "💡 Please specify room"

    return "💡 Light Agent: I can turn lights ON/OFF"


# ---------------- CLIMATE AGENT ----------------
def climate_agent(query):
    q = query.lower()

    if "set" in q or "temperature" in q:
        words = q.split()
        for w in words:
            if w.isdigit():
                home_state["temperature"] = int(w)
                return f"🌡️ Temperature set to {w}°C"

        return "🌡️ Please specify temperature (e.g., set temperature 24)"

    return f"🌡️ Current temperature is {home_state['temperature']}°C"


# ---------------- SECURITY AGENT ----------------
def security_agent(query):
    q = query.lower()

    if "lock" in q:
        home_state["doors"]["main_door"] = "LOCKED"
        return "🔒 Main door LOCKED"

    elif "unlock" in q:
        home_state["doors"]["main_door"] = "UNLOCKED"
        return "🔓 Main door UNLOCKED"

    elif "security on" in q:
        home_state["security_mode"] = "ON"
        return "🚨 Security mode ACTIVATED"

    elif "security off" in q:
        home_state["security_mode"] = "OFF"
        return "🚨 Security mode DEACTIVATED"

    return f"🔒 Door status: {home_state['doors']['main_door']}, Security: {home_state['security_mode']}"


# ---------------- AUTOMATION AGENT ----------------
def automation_agent(query):
    q = query.lower()

    if "good night" in q:
        home_state["lights"]["bedroom"] = "OFF"
        home_state["lights"]["living_room"] = "OFF"
        home_state["doors"]["main_door"] = "LOCKED"
        home_state["temperature"] = 22
        return "🌙 Good Night Mode activated: Lights OFF, Door LOCKED, Temp 22°C"

    if "morning" in q:
        home_state["lights"]["living_room"] = "ON"
        home_state["temperature"] = 24
        return "🌅 Morning Mode: Lights ON, Temp 24°C"

    return "⚙️ Automation Agent: Try 'good night' or 'morning mode'"