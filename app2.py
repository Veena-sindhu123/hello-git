def router(query):

    query_lower = query.lower()

    # Single-agent queries
    if "restaurant" in query_lower or "food" in query_lower:
        return food_agent(query)

    elif "budget" in query_lower or "cost" in query_lower:
        return budget_agent(query)

    elif "hotel" in query_lower:
        return hotel_agent(query)

    # Full travel planning query
    elif "trip" in query_lower or "plan" in query_lower:

        places = place_agent(query)
        food = food_agent(query)
        budget = budget_agent(query)
        hotel = hotel_agent(query)
        itinerary = itinerary_agent(query)

        final_response = f"""
# Travel Plan

## Places to Visit
{places}

## Food Recommendations
{food}

## Hotel Suggestions
{hotel}

## Budget Estimate
{budget}

## Day-wise Itinerary
{itinerary}
"""

        return final_response

    else:
        return place_agent(query)