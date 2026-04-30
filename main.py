import os
import asyncio
from dotenv import load_dotenv
from modules.memory_utils import get_memory
from modules.browser_navigation_service import open_last_link, open_resource

from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient

from modules.welcome import onboarding_welcome
from modules.knowledge_service import search_onboarding_knowledge
from modules.agent_instructions import ONBOARDING_AGENT_INSTRUCTIONS
from modules.action_service import get_next_best_action


load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


def show_welcome():
    return onboarding_welcome()


def search_knowledge(message: str):
    return search_onboarding_knowledge(message)


def suggest_next_action(context: str):
    return get_next_best_action(context)


def get_last_context():
    return get_memory("last_topic")


def open_latest_link():
    return open_last_link()


def open_resource_page(resource_name: str):
    return open_resource(resource_name)


client = OpenAIChatClient(
    api_key=api_key,
    model_id="gpt-4o-mini"
)


agent = Agent(
    client=client,
    instructions=ONBOARDING_AGENT_INSTRUCTIONS,
    tools=[
        show_welcome,
        search_knowledge,
        suggest_next_action,
        get_last_context,
        open_latest_link,
        open_resource_page,
    ],
    tool_mode="auto"
)


if __name__ == "__main__":

    async def test():
        print(await agent.run("WELCOME"))

    asyncio.run(test())