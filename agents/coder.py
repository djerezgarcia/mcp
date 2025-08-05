def coder_agent_handler(message):
    docs = message["inputs"]["documents"] 
    # Simulated logic to generate code from context
    code = f"# Auto-generated code based on context\nprint('{docs[0]}')"
    return {
        "sender": "coder_agent",
        "recipient": "executor_agent",
        "task": "execute_code",
        "inputs": {"code": code},
        "memory": {
            "conversation_id": message["memory"]["conversation_id"],
            "trace": message["memory"]["trace"] + ["coder_agent"]
        }
    }