from app.agent import query


def run():
    print("🚀 Automated ReAct Agent Started (type 'exit' to quit)\n")

    react_prompt = '''
You run in a loop of Thought, Action, PAUSE, Observation.

IMPORTANT RULES:
- You can ONLY use these actions:
  calculate, get_cost, wikipedia

- DO NOT invent new actions like ask_user

- Return ONLY ONE action at a time

- Format strictly:
  Thought: ...
  Action: tool_name: input
  PAUSE

- Do NOT generate Observation
- Do NOT generate final Answer until Observation is provided
'''.strip()

    while True:
        question = input("👤 You: ")

        if question.lower() == "exit":
            print("👋 Exiting...")
            break

        query(question, react_prompt)


if __name__ == "__main__":
    run()