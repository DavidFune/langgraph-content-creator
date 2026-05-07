from utils import get_env
from nodes.main import (
    plan_node,research_plan_node,
    generation_node,
    reflection_node,
    research_critique_node, should_continue
)
from langgraph.graph import END, StateGraph
from agents.agent_states import AgentState
from data.sqlite import memory


# Construção do Grafo
builder = StateGraph(AgentState)
builder.add_node("planner", plan_node)
builder.add_node("research_plan", research_plan_node)
builder.add_node("generate", generation_node)
builder.add_node("reflect", reflection_node)
builder.add_node("research_critique", research_critique_node)

builder.set_entry_point("planner")

builder.add_conditional_edges(
    "generate",
    should_continue,
    {END: END, "reflect": "reflect"}
)

builder.add_edge("planner", "research_plan")
builder.add_edge("research_plan", "generate")
builder.add_edge("reflect", "research_critique")
builder.add_edge("research_critique", "generate")

graph = builder.compile(checkpointer=memory)