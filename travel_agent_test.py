
import asyncio

from agent_framework import tool
from agent_framework.ollama import OllamaChatClient


# ==========================================
# TOOL: BOOK FLIGHT
# ==========================================

@tool
def book_flight(date: str, location: str) -> str:
    """Book travel given destination and travel date."""

    print("\n[Tool] Booking flight...")
    print(f"[Tool] Destination: {location}")
    print(f"[Tool] Travel Date: {date}")

    return f"Travel was booked to {location} on {date}"


# ==========================================
# MAIN: TRAVEL AGENT
# ==========================================

async def main():

    # Connect to local Ollama model
    provider = OllamaChatClient(
        model="llama3.2"
    )

    # Create Travel Agent
    agent = provider.as_agent(
        name="travel_agent",

        instructions="""
        You are a helpful Travel Booking Agent.

        Your responsibilities:
        1. Understand the user's travel request.
        2. Identify the destination.
        3. Identify the travel date.
        4. Use the book_flight tool to book the travel.
        5. Return the booking confirmation.

        Always use the book_flight tool when
        the user provides a destination and date.
        Do not claim a booking is completed unless
        the tool has returned successfully.
        """,

        tools=[book_flight],
    )

    # ======================================
    # EXECUTE TRAVEL AGENT
    # ======================================

    print("\n===================================")
    print("          TRAVEL AGENT")
    print("===================================")

    user_request = (
        "I'd like to go to New York on January 1, 2027"
    )

    print(f"\nUser Request: {user_request}")

    response = await agent.run(user_request)

    # ======================================
    # DISPLAY RESULT
    # ======================================

    print("\n===================================")
    print("          BOOKING RESULT")
    print("===================================")

    print(response.text)

    print("\n===================================")
    print("       WORKFLOW COMPLETED")
    print("===================================")


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    asyncio.run(main())
