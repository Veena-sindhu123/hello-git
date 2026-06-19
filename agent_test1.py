from langchain.agents import create_agent
from langchain.tools import tool

@tool
def light_control(command: str) -> str:
    """Control smart home lights"""
    return f"💡 Executed: {command}"

agent = create_agent(
    model="ollama:llama3",
    tools=[light_control]
)

response = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "Turn on bedroom light"}
        ]
    }
)

print(response)