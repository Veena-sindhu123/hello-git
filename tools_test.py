from langchain.tools import tool

@tool
def light_control(command: str):
    """Control smart home lights"""
    return f"Light action executed: {command}"

print(light_control.invoke("Turn on bedroom light"))