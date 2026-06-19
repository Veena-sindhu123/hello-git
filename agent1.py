from langchain.agents import initialize_agent, AgentType
from langchain_community.llms import Ollama
from tools import control_light, set_temp, security

# LLM (local or cloud)
llm = Ollama(model="llama3")

tools = [control_light, set_temp, security]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

def run_agent(query):
    return agent.run(query)