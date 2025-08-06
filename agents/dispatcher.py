import random

from .coder import coder_agent_handler
from .executor import executor_agent_handler
from .planner import planner_agent_handler
from .retreiver import retriever_agent_handler



def dispatch_mcp_message(message):
    routing_table = {
        "planner_agent": planner_agent_handler,
        "retriever_agent": retriever_agent_handler,
        "coder_agent": coder_agent_handler,
        "executor_agent": executor_agent_handler
    }
    recipient = message.get("recipient")
    if not recipient:
        raise ValueError("Message must contain a 'recipient' field")
    if recipient not in routing_table:
        raise ValueError(f"No handler found for agent: {recipient}")
    return routing_table[recipient](message)

def resolve_recipient_by_role(role):
    # For example, randomly distribute among available agents of a role
    role_map = {
        "retriever": ["retriever_agent"],
        "coder": ["coder_agent"]
    }
    return random.choice(role_map[role])

def dynamic_dispatch(message):
    role = message.get("role")
    if not message.get("recipient") and role:
        recipient = resolve_recipient_by_role(role)
        message["recipient"] = recipient
    return dispatch_mcp_message(message)

def planner_agent_handler(message):
    goal = message["inputs"].get("goal", "")
    if "search" in goal:
        task = "fetch_info"
        next_role = "retriever"
    elif "code" in goal:
        task = "generate_code"
        next_role = "coder"
    else:
        task = "log_request"
        next_role = "executor"
    return {
        "sender": "planner_agent",
        "recipient": resolve_recipient_by_role(next_role),
        "role": next_role,
        "task": task,
        "inputs": {"query": goal},
        "memory": {
            "conversation_id": message["memory"]["conversation_id"],
            "trace": message["memory"].get("trace", []) + ["planner_agent"]
        }
    }

def has_visited(agent_name, message):
    return agent_name in message.get("memory", {}).get("trace", [])

def safe_dispatch(message):
    if has_visited(message["recipient"], message):
        raise RuntimeError(f"Cycle detected: {message['recipient']} already visited")
    return dispatch_mcp_message(message)

def log_route(message):
    print(f"[ROUTE] {message['sender']} → {message['recipient']} | task: {message['task']}")