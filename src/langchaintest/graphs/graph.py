import os
from pathlib import Path

from langchain.agents import create_agent
from langchaintest.checkpoints.checkpoint import checkpointer
from langchaintest.llms.llm import model
from langchaintest.tools.weather_tools import get_user_location, get_weather_for_location
from langchaintest.utils import PROJECT_ROOT

# Load system prompt from markdown file
prompt_path = PROJECT_ROOT / "src" / "langchaintest" / "prompts" / "system-prompt.md"
with open(prompt_path, 'r', encoding='utf-8') as f:
    SYSTEM_PROMPT = f.read()

# Create a LangChain agent with tools
agent = create_agent(
    model,
    [get_user_location, get_weather_for_location],
    checkpointer=checkpointer,
    system_prompt=SYSTEM_PROMPT
)