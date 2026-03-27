from app.agent import Agent


def run():
    print("🚀 Reactive Agent Started (type 'exit' to quit)\n")

    agent = Agent(system="You are a helpful AI assistant.")

    while True:
        user_input = input("👤 You: ")

        if user_input.lower() == "exit":
            print("👋 Exiting...")
            break

        response = agent(user_input)
        print(f"🤖 Agent: {response}\n")


if __name__ == "__main__":
    run()