from app.agent import Agent


def run():
    print("🚀 ReAct Agent Started (type 'exit' to quit)\n")

    react_prompt = '''
You run in a loop of Thought, Action, PAUSE, Observation.
At the end of the loop you output an Answer
Use Thought to describe your thoughts about the question you have been asked.
Use Action to run one of the actions available to you - then return PAUSE.
Observation will be the result of running those actions.

Your available actions are:

calculate:
e.g. calculate: 4 * 7 / 3

get_cost:
e.g. get_cost: book

wikipedia:
e.g. wikipedia: LangChain

Always look things up on Wikipedia if you have the opportunity to do so.
'''.strip()

    agent = Agent(system=react_prompt)

    while True:
        user_input = input("👤 You: ")

        if user_input.lower() == "exit":
            print("👋 Exiting...")
            break

        response = agent(user_input)

        print("\n✅ FINAL ANSWER:\n", response)
        print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    run()