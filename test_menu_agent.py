
import asyncio

from agent_framework import Agent
from agent_framework.ollama import OllamaChatClient


async def main():

    # Connect to the local Ollama model.
    provider = OllamaChatClient(model="llama3.2")

    # Define our local AI agent.
    agent = Agent(
        client=provider,
        name="menu-host",
        instructions=(
            "You are a restaurant menu assistant. "
            "Today's menu includes clam chowder, "
            "Cobb salad, and chai tea. "
            "Answer questions using only this menu."
        ),
    )

    # Create a conversation session.
    session = agent.create_session()

    try:
        questions = [
            "What is today's soup?",
            "Which drink goes with it?",
        ]

        for question in questions:
            print(f"\nUser: {question}")

            response = await agent.run(
                question,
                session=session
            )

            print(f"Agent: {response.text}")

    finally:
        await provider.close()


if __name__ == "__main__":
    asyncio.run(main())
