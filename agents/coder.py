import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.callbacks import StdOutCallbackHandler

load_dotenv() 
api_key = os.getenv("OPENAI_API_KEY")
langchain_api_key = os.getenv("LANGCHAIN_API_KEY")

def coder_agent_handler(message):
    """
    Handles messages for the coder agent, using an LLM to generate code.
    """
    debug_handler = StdOutCallbackHandler()

    llm = ChatOpenAI(
        model="gpt-4o", # Use the latest function-enabled model     
        temperature=0.3,
        openai_api_key=api_key,
        verbose=True,
        callbacks=[debug_handler]
    )

    # Define a prompt template for the LLM
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "You are an Okta developer expert on executing Okta API calls using python for all type of specific task. Write a complete, self-contained Python script to solve the user's request. Do not include any text before or after the code. Just the code block itself."),
        ("human", "Write a python script that does the following: {query}")
    ])
    
    # Create a simple LangChain chain
    chain = prompt_template | llm | StrOutputParser()

    # The query is extracted from the incoming message
    query = message["inputs"]["query"]

    # Use the LLM to generate the Python code
    try:
        generated_code = chain.invoke({"query": query})
    except Exception as e:
        generated_code = f"# Error: Failed to generate code with LLM. {e}"

    # Return the generated code to the executor agent
    return {
        "sender": "coder_agent",
        "recipient": "executor_agent",
        "task": "execute_code",
        "inputs": {"code": generated_code},
        "memory": {
            "conversation_id": message["memory"]["conversation_id"],
            "trace": message["memory"]["trace"] + ["coder_agent"]
        }
    }
