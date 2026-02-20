from langchain.agents import create_agent

from my_agent.model.chat_model import doubao_seed
from my_agent.tools.search_tool import search_tool


search_agent = create_agent(
    model= doubao_seed(),
    tools=[search_tool],
    system_prompt="You are a helpful assistant that can search for information using the search tool.",
)

