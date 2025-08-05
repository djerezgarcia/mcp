from multi_agent.agents.coder import coder_agent_handler
from multi_agent.agents.executor import executor_agent_handler
from multi_agent.agents.planner import planner_agent_handler
from multi_agent.agents.retreiver import retriever_agent_handler


def dispatch(message):
    handlers = {
        "planner_agent": planner_agent_handler,
        "retriever_agent": retriever_agent_handler,
        "coder_agent": coder_agent_handler,
        "executor_agent": executor_agent_handler
    }
    recipient = message["recipient"]
    return handlers[recipient](message)