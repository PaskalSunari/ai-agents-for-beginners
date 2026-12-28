
# ============================================================
# Microsoft Agent Framework + Ollama + Llama 3.2
#
# Learning exercises:
# 1. Basic AI Agent and Conversation Sessions
# 2. Tools (Python Function Calling)
# 3. Multi-Agent Coordination
#
# ============================================================

import asyncio

# Microsoft Agent Framework
from agent_framework import Agent

# Local Ollama integration
from agent_framework.ollama import OllamaChatClient


# ============================================================
# EXERCISE 2: DEFINE TOOLS
# ============================================================

# A tool is simply a Python function that an AI agent can invoke.
# The agent decides when to call it based on the user's request.

def get_weather(location: str) -> str:
    """
    Get the current weather for a location.

    This is a simulated weather tool.
    It does not call a real weather API.
    """
    print(f"\n[TOOL EXECUTED] Getting weather for {location}...")

    return f"The weather in {location} is sunny, 72°F."


# This tool will be used by our executor agent.
def execute_tool(task: str) -> str:
    """
    Execute a task provided by the planner agent.

    This is a simulated execution tool.
    It does not perform real-world actions.
    """
    print(f"\n[TOOL EXECUTED] Executing task: {task}")

    return f"Successfully completed the following task: {task}"


# ============================================================
# MAIN ASYNCHRONOUS FUNCTION
# ============================================================

async def main():

    # --------------------------------------------------------
    # STEP 1: CONFIGURE THE LLM PROVIDER
    # --------------------------------------------------------

    print("\n======================================")
    print("CONFIGURING LOCAL OLLAMA MODEL")
    print("======================================")

    # CHANGED: Use local Ollama instead of Microsoft Foundry.
    # No Azure credentials or Azure subscription are required.
    provider = OllamaChatClient(
        model="llama3.2",
    )


    # ========================================================
    # EXERCISE 1: BASIC AGENT AND CONVERSATION SESSION
    # ========================================================

    print("\n======================================")
    print("EXERCISE 1: BASIC AI AGENT")
    print("======================================")

    # Create an AI agent using the Ollama provider.
    agent = Agent(
        client=provider,
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    # Create a session to maintain conversation history.
    session = agent.create_session()

    # First message
    print("\n[USER] My name is Paskal and I am a .NET developer.")

    response = await agent.run(
        "My name is Paskal and I am a .NET developer.",
        session=session
    )

    print("[AGENT]", response.text)

    # Follow-up message
    print("\n[USER] What is my name and what programming platform do I use?")

    follow_up = await agent.run(
        "What is my name and what programming platform do I use?",
        session=session
    )

    print("[AGENT]", follow_up.text)


    # ========================================================
    # EXERCISE 2: TOOLS / FUNCTION CALLING
    # ========================================================

    print("\n======================================")
    print("EXERCISE 2: TOOLS / FUNCTION CALLING")
    print("======================================")

    # Create a weather agent.
    # NEW: Register get_weather as a tool.
    weather_agent = Agent(
        client=provider,
        name="weather_agent",
        instructions=(
            "You are a weather assistant. "
            "When someone asks about weather, "
            "use the get_weather tool to retrieve the weather. "
            "Do not invent weather information."
        ),
        tools=[get_weather],
    )

    # Ask a question that should trigger the Python function.
    print("\n[USER] What is the weather like in Kathmandu?")

    weather_response = await weather_agent.run(
        "What is the weather like in Kathmandu? "
        "Please use your weather tool."
    )

    print("[WEATHER AGENT]", weather_response.text)


    # ========================================================
    # EXERCISE 3: MULTI-AGENT COORDINATION
    # ========================================================

    print("\n======================================")
    print("EXERCISE 3: MULTI-AGENT COORDINATION")
    print("======================================")

    # --------------------------------------------------------
    # AGENT 1: PLANNER
    # --------------------------------------------------------

    # The planner specializes in breaking tasks into steps.
    planner = Agent(
        client=provider,
        name="planner",
        instructions=(
            "You are a planning assistant. "
            "Break complex tasks into clear, numbered steps. "
            "Do not execute the tasks. Only create a plan."
        ),
    )

    # --------------------------------------------------------
    # AGENT 2: EXECUTOR
    # --------------------------------------------------------

    # The executor specializes in executing planned tasks.
    # NEW: Register execute_tool for the executor.
    executor = Agent(
        client=provider,
        name="executor",
        instructions=(
            "You are an execution assistant. "
            "You receive plans from the planner. "
            "Use the execute_tool function to execute the planned steps. "
            "Report the execution results clearly."
        ),
        tools=[execute_tool],
    )

    # --------------------------------------------------------
    # COORDINATION BETWEEN THE TWO AGENTS
    # --------------------------------------------------------

    user_task = "Plan a three-day trip to Paris."

    print("\n[USER TASK]", user_task)

    # First, ask the planner to create a plan.
    print("\n--- PLANNER AGENT ---")

    plan = await planner.run(user_task)

    print("[PLANNER OUTPUT]")
    print(plan.text)

    # Next, pass the planner's output to the executor.
    print("\n--- EXECUTOR AGENT ---")

    execution_result = await executor.run(
        "Execute the following plan. "
        "Use execute_tool for the planned tasks:\n\n"
        + plan.text
    )

    print("[EXECUTOR OUTPUT]")
    print(execution_result.text)


    # ========================================================
    # END OF LEARNING EXERCISES
    # ========================================================

    print("\n======================================")
    print("ALL EXERCISES COMPLETED!")
    print("======================================")


# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

# asyncio.run() starts the asynchronous application.
if __name__ == "__main__":
    asyncio.run(main())
