from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    response = llm.invoke(question)

    print("Agent:", response.content)