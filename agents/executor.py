def executor_agent_handler(message):
    code = message["inputs"]["code"]
    try:
        exec_locals = {}
        exec(code, {}, exec_locals)
        output = exec_locals
    except Exception as e:
        output = f"Execution failed: {e}"
    return {
        "sender": "executor_agent",
        "recipient": "planner_agent",
        "task": "report_result",
        "inputs": {"result": output},
        "memory": {
            "conversation_id": message["memory"]["conversation_id"],
            "trace": message["memory"]["trace"] + ["executor_agent"]
        }
    }