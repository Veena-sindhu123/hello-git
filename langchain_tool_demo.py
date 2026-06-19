from langchain.tools import tool

@tool
def light_control(command: str) -> str:
    """Control smart home lights"""
    return f"💡 Executed: {command}"

result = light_control.invoke("Turn on bedroom light")

print(result)