


def planner_agent(state):
    intent = state["intent"]

    if intent == "email":
        return {**state, "next": "email"}
    elif intent == "research":
        return {**state, "next": "research"}
    else:
        return {**state, "next": "unknown"}