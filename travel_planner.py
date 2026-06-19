from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

while True:
    query = input("\nEnter your travel request (or 'exit'): ")

    if query.lower() == "exit":
        break

    prompt = f"""
    You are an expert travel planner.

    Create a travel plan for:
    {query}

    Include:
    1. Places to visit
    2. Day-wise itinerary
    3. Food recommendations
    4. Estimated budget
    5. Travel tips
    """

    response = llm.invoke(prompt)

    print("\nTravel Plan:\n")
    print(response.content)