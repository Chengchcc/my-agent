from langchain.agents import create_agent

from my_agent.model.chat_model import doubao_seed
from my_agent.tools.search_tool import search_tool
from my_agent.tools.skills_tool import list_skills, load_skill, get_skill_script
from my_agent.tools.execute_skill_tool import execute_skill_tool


search_agent = create_agent(
    model= doubao_seed(),
    tools=[search_tool, list_skills, load_skill, get_skill_script, execute_skill_tool],
    system_prompt="You are a helpful assistant that can search for information using the search tool and execute skills. Use list_skills to see available skills, load_skill to get skill details, and execute_skill to run a skill.",
)

