from langgraph.graph import StateGraph,END
from langchain_core.agents import AgentAction,AgentFinish

from nodes import reason_node,act_node
from react_state import AgentState

REASON_NODE = 'reason_node'
ACT_NODE = 'act_node'

def should_continue(state:AgentState)->str:
    if isinstance(state['agent_outcome'],AgentFinish):
        return END
    return ACT_NODE


flow = StateGraph(AgentState)

flow.add_node(REASON_NODE,reason_node)
flow.add_node(ACT_NODE,act_node)

flow.set_entry_point(REASON_NODE)
flow.add_edge(ACT_NODE,REASON_NODE)
flow.add_conditional_edges(REASON_NODE,should_continue,path_map={
    'act_node':ACT_NODE,
    '__end__':END
})

app = flow.compile()

# print(app.get_graph().draw_mermaid())

result = app.invoke({
    "input":"when was Chandrayaan-2 is launched and how many days ago was that from this instant?"
})

print(result)