# from app.agent import Agent


# def run():
#     print("🚀 Reactive Agent Started (type 'exit' to quit)\n")

#     agent = Agent(system="You are a helpful AI assistant.")

#     while True:
#         user_input = input("👤 You: ")

#         if user_input.lower() == "exit":
#             print("👋 Exiting...")
#             break

#         response = agent(user_input)
#         print(f"🤖 Agent: {response}\n")


# if __name__ == "__main__":
#     run()


from app.agent import Agent


def run():
    print("🚀 ReAct Agent Started (type 'exit' to quit)\n")

    # ✅ ReAct System Prompt
    react_prompt = '''
You run in a loop of Thought, Action, PAUSE, Observation.
At the end of the loop you output an Answer
Use Thought to describe your thoughts about the question you have been asked.
Use Action to run one of the actions available to you - then return PAUSE.
Observation will be the result of running those actions.

Your available actions are:

calculate:
e.g. calculate: 4 * 7 / 3
Runs a calculation and returns the number - uses Python so be sure to use floating point syntax if necessary

get_cost:
e.g. get_cost: book
returns the cost of a book

wikipedia:
e.g. wikipedia: LangChain
Returns a summary from searching Wikipedia

Always look things up on Wikipedia if you have the opportunity to do so.

Example session #1:

Question: How much does a pen cost?
Thought: I should look the pen cost using get_cost
Action: get_cost: pen
PAUSE

You will be called again with this:

Observation: A pen costs $5

You then output:

Answer: A pen costs $5


Example session #2

Question: What is the capital of France?
Thought: I should look up France on Wikipedia
Action: wikipedia: France
PAUSE

You will be called again with this:

Observation: France is a country. The capital is Paris.

You then output:

Answer: The capital of France is Paris
'''.strip()

    # ✅ Initialize Agent with ReAct behavior
    agent = Agent(system=react_prompt)

    while True:
        user_input = input("👤 You: ")

        if user_input.lower() == "exit":
            print("👋 Exiting...")
            break

        response = agent(user_input)

        print("\n🤖 Agent Response:")
        print(response)
        print("\n" + "-" * 50 + "\n")


if __name__ == "__main__":
    run()