import uuid
import json
from agents.dispatcher import dynamic_dispatch

# This is a helper function to print the messages in a readable format.
def log_message(message):
    """
    Prints a formatted representation of a message dictionary.
    """
    print("[MCP MESSAGE]")
    print(json.dumps(message, indent=2))

if __name__ == "__main__":
    # --- Test Case 1: Plan -> Code -> Execute ---
    print("--- Starting Agent Test Run 1: Code Generation and Execution ---")
    
    # Define a goal for the multi-agent system.
    # The `planner_agent` will interpret this and route it to the appropriate agent.
    goal_code = "Generate and execute code that prints all the users in mytest.okta.com Okta tenant. The API Call must return only the users called 'David'"
    
    # Create the initial message to kick off the process.
    # It is directed to the `planner_agent`.
    initial_message_code = {
        "sender": "user",
        "recipient": "planner_agent",
        "task": "plan_and_execute",
        "inputs": {"goal": goal_code},
        "memory": {
            "conversation_id": str(uuid.uuid4()),
            "trace": []
        }
    }

    # Start the message passing loop.
    current_message = initial_message_code
    log_message(current_message)

    # Continue dispatching messages as long as there is a recipient.
    while current_message.get("recipient"):
        print("-" * 50)
        try:
            # The `dynamic_dispatch` function routes the message to the next agent.
            current_message = dynamic_dispatch(current_message)
            log_message(current_message)
            
            # The `executor_agent` returns the result to the `planner_agent`.
            # To prevent a continuous loop, we stop after the result is returned.
            if current_message.get("task") == "report_result":
                print("\n--- Test Run 1 Complete: Code Execution Result ---")
                print(f"Result from executor_agent: {current_message['inputs']['result']}")
                break

        except ValueError as e:
            print(f"Error during dispatch: {e}")
            break
            
    # --- Test Case 2: Plan -> Retrieve ---
    print("\n\n--- Starting Agent Test Run 2: Information Retrieval ---")
    
    # Define a new goal for a different agent flow.
    goal_retrieve = "search for recent technology news"
    
    # Create a new initial message for the retrieval task.
    initial_message_retrieve = {
        "sender": "user",
        "recipient": "planner_agent",
        "task": "plan_and_execute",
        "inputs": {"goal": goal_retrieve},
        "memory": {
            "conversation_id": str(uuid.uuid4()),
            "trace": []
        }
    }
    
    current_message = initial_message_retrieve
    log_message(current_message)

    # Continue dispatching messages.
    while current_message.get("recipient"):
        print("-" * 50)
        try:
            current_message = dynamic_dispatch(current_message)
            log_message(current_message)

            # The retriever agent handler in the original file attempts to send the message
            # to a "summarizer_agent", which does not exist in the provided code.
            # This will result in an error. The output below shows this issue.
            # To fix this, you would either need to create a `summarizer_agent`
            # or modify the `retriever_agent_handler` to route to a different, existing agent.
            if current_message.get("recipient") == "summarizer_agent":
                print("\n--- Test Run 2 Complete: Retriever Result ---")
                print(f"Result from retriever_agent: {current_message['inputs']['articles']}")
                break
                
        except ValueError as e:
            print(f"Error during dispatch: {e}")
            break