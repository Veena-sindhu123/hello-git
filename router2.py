def router(query):

    query = query.lower()

    if "food" in query or "restaurant" in query:
        return food_agent(query)

    elif "budget" in query or "cost" in query:
        return budget_agent(query)

    else:
        return place_agent(query)