import os

from langchain.tools import tool
from tavily import TavilyClient


tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool("search", parse_docstring=True)
def search_tool(query: str):
    """Search for information using the Tavily API.

    Args:
        query: The search query string.
    """

    results = tavily_client.search(query, num_results=5)
    return results


# if __name__ == "__main__":
#     query = "What is the capital of France?"
#     print(search_tool.invoke(query))