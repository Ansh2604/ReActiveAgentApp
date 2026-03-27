from app.agent import Agent
from app.tools import known_actions
import re


def run():
    print("🚀 Manual ReAct Agent Started (type 'exit' to quit)\n")

    react_prompt = '''
You run in a loop of Thought, Action, PAUSE, Observation.

IMPORTANT RULES:
- Return ONLY ONE action at a time
- Format strictly:
  Thought: ...
  Action: tool_name: input
  PAUSE

- Do NOT generate Observation
- Do NOT generate final Answer until Observation is provided
'''.strip()

    agent = Agent(system=react_prompt)

    while True:
        question = input("👤 You: ")

        if question.lower() == "exit":
            print("👋 Exiting...")
            break

        # Step 1: Ask Agent
        response = agent(question)
        print("\n🧠 Agent:\n", response)

        # Step 2: Loop for actions
        while True:
            match = re.search(r"Action:\s*(\w+):\s*(.*)", response)

            # If no action → final answer
            if not match:
                print("\n✅ FINAL ANSWER:\n", response)
                print("\n" + "=" * 60 + "\n")
                break

            action_name = match.group(1).strip()
            action_input = match.group(2).strip()

            print(f"\n⚙️ Executing: {action_name}({action_input})")

            if action_name in known_actions:
                result = known_actions[action_name](action_input)
            else:
                result = "Unknown action"

            observation = f"Observation: {result}"
            print("🔍", observation)

            # Step 3: Send observation back
            response = agent(observation)
            print("\n🧠 Agent:\n", response)


if __name__ == "__main__":
    run()