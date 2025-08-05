from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import initialize_agent, AgentType
from langchain.callbacks import StdOutCallbackHandler
import json

@tool
def fetch_news(query: str, limit: int = 3) -> list: 
    """Fetches recent articles based on a query.""" 
    return [f"Article {i+1}: {query} result" for i in range(limit)]

def retriever_agent_handler(message):
    """Handles messages for the retriever agent."""
    inputs = message.get("inputs", {}) 
    query = inputs.get("query")
    limit = inputs.get("limit", 3)  
    articles = fetch_news(query=query, limit=limit)  
    return {
        "type": "retriever_agent_response",
        "sender": "retriever_agent", 
        "recipient": "summarizer_agent", 
        "task": "summarize_articles", 
        "inputs": {"articles": articles}, 
        "memory":  
            {
                "conversation_id": message["memory"]["conversation_id"], 
                "trace": message["memory"].get("trace", []) + ["retriever_agent"]
            }
    }

def log_message(message):
    print("[MCP MESSAGE]")
    print(json.dumps(message, indent=2))
         
    