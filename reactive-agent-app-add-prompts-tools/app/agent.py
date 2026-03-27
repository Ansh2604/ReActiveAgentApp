import re
from openai import OpenAI
from app.config import OPENAI_API_KEY, MODEL, TEMPERATURE
from app.tools import known_actions

client = OpenAI(api_key=OPENAI_API_KEY)


class Agent:
    def __init__(self, system: str = ""):
        self.system = system
        self.messages = []

        if self.system:
            self.messages.append({
                "role": "system",
                "content": self.system
            })

    def __call__(self, prompt: str):
        self.messages.append({
            "role": "user",
            "content": prompt
        })

        return self.run_react_loop()

    def run_react_loop(self, max_turns=5):
        for _ in range(max_turns):

            response = self.execute()
            print("\n🧠 RAW RESPONSE:\n", response)

            # Check for final answer
            if "Answer:" in response:
                self.messages.append({
                    "role": "assistant",
                    "content": response
                })
                return response

            # Extract action
            action_match = re.search(r"Action:\s*(\w+):\s*(.*)", response)

            if not action_match:
                return "❌ No valid action found."

            action_name = action_match.group(1)
            action_input = action_match.group(2)

            print(f"⚙️ Action Detected: {action_name} -> {action_input}")

            # Execute tool
            if action_name in known_actions:
                result = known_actions[action_name](action_input)
            else:
                result = f"Unknown action: {action_name}"

            print(f"🔍 Observation: {result}")

            # Add Observation back to messages
            self.messages.append({
                "role": "assistant",
                "content": response
            })

            self.messages.append({
                "role": "user",
                "content": f"Observation: {result}"
            })

        return "❌ Max iterations reached without final answer."

    def execute(self):
        completion = client.chat.completions.create(
            model=MODEL,
            temperature=TEMPERATURE,
            messages=self.messages
        )

        return completion.choices[0].message.content