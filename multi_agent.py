from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

def intent_agent(query):
    return llm.invoke(f"""
    Classify this user query into one category:
    1. billing
    2. technical
    3. general

    Query: {query}

    Only return one word.
    """)

def response_agent(query):
    return llm.invoke(f"""
    You are a customer support agent.
    Answer this query simply:

    {query}
    """)

def escalation_agent(query):
    return llm.invoke(f"""
    This is a complex issue.

    Create a support ticket message and apologize politely.

    Issue: {query}
    """)

# MAIN SYSTEM
query = input("Customer: ")

intent = intent_agent(query).content.strip().lower()

print("\nDetected Intent:", intent)

if "billing" in intent:
    print("\n=== RESPONSE AGENT ===\n")
    print(response_agent(query).content)

elif "technical" in intent:
    print("\n=== RESPONSE AGENT ===\n")
    print(response_agent(query).content)

else:
    print("\n=== ESCALATION AGENT ===\n")
    print(escalation_agent(query).content)