from langchain.agents import initialize_agent, AgentType
from langchain_community.llms import Ollama
from tools import light_control

llm = Ollama(model="llama3")

tools = [light_control]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

response = agent.run("Turn on bedroom light")

print(response)