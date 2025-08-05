
def planner_agent_handler(message): 
    goal = message["inputs"]["goal"]
    return {
        "sender": "planner_agent", 
        "recipient": "retriever_agent",
        "role": "retriever",
        "task": "collect_context",
        "inputs": {"query": goal},
        "memory": { 
            "conversation_id": message["memory"]["conversation_id"],
            "trace": message["memory"].get("trace", []) + ["planner_agent"]
        }
    } 
    