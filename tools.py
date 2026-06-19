from langchain.tools import tool
from state import home_state

@tool
def control_light(text: str):
    """Turn lights ON/OFF"""
    t = text.lower()

    if "bedroom on" in t:
        home_state["lights"]["bedroom"] = "ON"
        return "💡 Bedroom light ON"

    if "bedroom off" in t:
        home_state["lights"]["bedroom"] = "OFF"
        return "💡 Bedroom light OFF"

    return "💡 Specify: bedroom on/off"


@tool
def set_temp(text: str):
    """Set temperature"""
    for w in text.split():
        if w.isdigit():
            home_state["temperature"] = int(w)
            return f"🌡️ Temperature set to {w}°C"

    return "🌡️ Provide value like 24"


@tool
def security(text: str):
    """Security control"""
    t = text.lower()

    if "lock" in t:
        home_state["door"] = "LOCKED"
        return "🔒 Door locked"

    if "unlock" in t:
        home_state["door"] = "UNLOCKED"
        return "🔓 Door unlocked"

    return "🔒 Security updated"