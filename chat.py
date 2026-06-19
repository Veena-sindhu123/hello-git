from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

while True:
    query = input("You: ")

    if query.lower() == "exit":
        break

    response = llm.invoke(query)

    print("AI:", response.content)