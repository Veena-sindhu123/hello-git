from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

# 1. Intent Agent
def intent_agent(query):
    return llm.invoke(f"""
    Classify this user query into one category:
    1. billing
    2. technical
    3. general

    Query: {query}

    Only return one word.
    """)

# 2. Sentiment Agent
def sentiment_agent(query):
    return llm.invoke(f"""
    Classify the sentiment of this query:
    positive, neutral, or negative

    Query: {query}

    Return only one word.
    """)

# 3. Response Agent
def response_agent(query):
    return llm.invoke(f"""
    You are a customer support agent.

    Answer this query simply:

    {query}
    """)

# 4. Escalation Agent
def escalation_agent(query):
    return llm.invoke(f"""
    This customer issue requires escalation.

    Apologize politely and inform the customer
    that the issue will be reviewed by the support team.

    Issue: {query}
    """)

# 5. Ticket Agent
def ticket_agent(query):
    return llm.invoke(f"""
    Create a support ticket.

    Issue: {query}

    Format:
    Ticket ID: TKT001
    Status: Open
    Issue: <issue>
    """)

# 6. Feedback Agent
def feedback_agent():
    return """
Please rate our service:
1 - Poor
2 - Fair
3 - Good
4 - Very Good
5 - Excellent
"""

# MAIN SYSTEM
query = input("Customer: ")

intent = intent_agent(query).content.strip().lower()
sentiment = sentiment_agent(query).content.strip().lower()

print("\nDetected Intent:", intent)
print("Detected Sentiment:", sentiment)

# Billing or Technical
if "billing" in intent or "technical" in intent:

    print("\n=== RESPONSE AGENT ===")
    print(response_agent(query).content)

    # Escalate only if sentiment is negative
    if "negative" in sentiment:

        print("\n=== ESCALATION AGENT ===")
        print(escalation_agent(query).content)

        print("\n=== TICKET AGENT ===")
        print(ticket_agent(query).content)

# General Queries
else:

    print("\n=== RESPONSE AGENT ===")
    print(response_agent(query).content)

print("\n=== FEEDBACK AGENT ===")
print(feedback_agent())