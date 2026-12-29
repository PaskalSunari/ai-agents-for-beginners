from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

AGENT_NAME = "flight-assistant-demo"
MODEL = "llama3.2:latest"

INSTRUCTIONS = """
You are a helpful flight-information assistant.

Answer only using the fictional flight information below.

Fictional flight information:

Flight number: Northstar 204
Departure city: London
Destination city: Paris
Departure time: 10:30

Rules:
1. Answer questions using only the provided information.
2. Remember the conversation and understand follow-up questions.
3. Do not invent missing flight information.
4. Do not claim to access live flight schedules.
5. Do not claim to check seat availability.
6. Do not claim to book tickets.
7. If information is unavailable, explain that it is not
   provided in this fictional exercise.
"""
Messages = [
    {
        "role": "system",
        "content": INSTRUCTIONSe
    }
    ]


def ask_agent(question):
    Messages.append({
        "role": "user",
        "content": question
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=Messages,
        temperature=0.2
    )

    answer = response.choices[0].message.content

    Messages.append({
        "role": "assistant",
        "content": answer
    })

    return answer


def main():
    print("=" * 50)
    print(f"Agent: {AGENT_NAME}")
    print(f"Model: {MODEL}")
    print("=" * 50)

    print("\nFlight Assistant is ready!")
    print("Type 'exit' to quit.")
    print("Type 'reset' to start a new conversation.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye !")
            break

        if question.lower() == "reset":
            Messages.clear()
            Messages.append({
                "role": "system",
                "content": INSTRUCTIONS
            })
            print("\nConversation rest.\n")
            continue
        if not question:
            continue

        try:
            answer = ask_agent(question)
            print(f"\nAgent: {answer}\n")
        except Exception as error:
            print(f"\nError: {error}\n")

if __name__ == "__main__":
    main()
