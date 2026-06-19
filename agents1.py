from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

def place_agent(query):
    return llm.invoke(f"You are a travel expert. {query}").content

def food_agent(query):
    return llm.invoke(f"You are a food expert. {query}").content

def budget_agent(query):
    return llm.invoke(f"You are a budget planner. {query}").content

def router(query):
    query = query.lower()

    if "food" in query:
        return food_agent(query)

    elif "budget" in query or "cost" in query:
        return budget_agent(query)

    else:
        return place_agent(query)

while True:
    query = input("Ask: ")

    if query.lower() == "exit":
        break

    print(router(query))