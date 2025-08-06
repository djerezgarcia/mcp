import json
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.tools import tool
from langchain.callbacks import StdOutCallbackHandler

load_dotenv() 
api_key = os.getenv("OPENAI_API_KEY")
langchain_api_key = os.getenv("LANGCHAIN_API_KEY")

# @tool decorator is for LangChain's native agent capabilities, not directly used in the current dispatcher logic.
# However, it's good practice to keep it for potential future integration.
@tool
def fetch_news(query: str, limit: int = 3) -> list:
    """
    Uses an LLM to simulate fetching and summarizing recent news articles.
    
    This function demonstrates how you would use an LLM to process a query
    and generate a response that mimics a real-world tool call.
    """

    debug_handler = StdOutCallbackHandler()

    llm = ChatOpenAI(
        model="gpt-4o", # Use the latest function-enabled model     
        temperature=0.3,
        openai_api_key=api_key,
        verbose=True,
        callbacks=[debug_handler]
    )
    
    # Define a prompt to simulate news retrieval and summarization
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that summarizes recent news based on a query. Provide a list of 3 fictional but plausible news headlines and a brief summary for each. Respond in a markdown list format."),
        ("human", "Summarize news for the following query: {query}")
    ])
    
    chain = prompt_template | llm | StrOutputParser()
    
    try:
        # Invoke the LLM to generate the articles
        llm_response = chain.invoke({"query": query})
        # The response is a string, which we will return directly to the next agent.
        return [llm_response]
    except Exception as e:
        return [f"Error: Failed to fetch news with LLM. {e}"]

def retriever_agent_handler(message):
    """
    Handles messages for the retriever agent.
    """
    inputs = message.get("inputs", {})
    query = inputs.get("query")
    
    # Use the LLM-driven "tool" to get the "articles"
    articles = fetch_news(query=query)
    
    # NOTE: The original code passed the message to a non-existent "summarizer_agent".
    # We are now handling the "summary" within the retriever agent itself for this example.
    # The message is now sent back to the user or another agent to report the result.
    return {
        "type": "retriever_agent_response",
        "sender": "retriever_agent",
        "recipient": "user",  # We now send the message back to the 'user' to end the flow.
        "task": "report_result",
        "inputs": {"articles": articles},
        "memory":
            {
                "conversation_id": message["memory"]["conversation_id"],
                "trace": message["memory"].get("trace", []) + ["retriever_agent"]
            }
    }
