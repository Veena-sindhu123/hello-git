from langchain.tools import tool

@tool
def light_control(command: str):
    """Control smart home lights"""
    return f"💡 Executed: {command}"