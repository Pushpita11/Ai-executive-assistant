from langgraph.graph import StateGraph, END

from agents.intent_agent import intent_agent
from agents.planner_agent import planner_agent
from agents.email_agent import email_agent
from agents.research_agent import research_agent


def create_workflow():

    workflow = StateGraph(dict)

    workflow.add_node("intent", intent_agent)
    workflow.add_node("planner", planner_agent)
    workflow.add_node("email", email_agent)
    workflow.add_node("research", research_agent)

    workflow.set_entry_point("intent")

    workflow.add_edge("intent", "planner")

    workflow.add_conditional_edges(
        "planner",
        lambda state: state["next"],
        {
            "email": "email",
            "research": "research",
        }
    )

    workflow.add_edge("email", END)
    workflow.add_edge("research", END)

    return workflow.compile()