from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

while True:
    query = input("Ask: ")

    if query.lower() == "exit":
        break

    response = llm.invoke(
        f"""
        You are a travel planner.
        {query}

        Include:
        - Places to visit
        - Food recommendations
        - Budget estimate
        """
    )

    print(response.content)