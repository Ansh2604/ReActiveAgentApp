import re
from openai import OpenAI
from app.config import OPENAI_API_KEY, MODEL, TEMPERATURE
from app.tools import known_actions

client = OpenAI(api_key=OPENAI_API_KEY)

# ✅ STRICT regex (FIXED)
action_re = re.compile(r'^Action:\s*(\w+):\s*(.*)$')


class Agent:
    def __init__(self, system: str = ""):
        self.system = system
        self.messages = []

        if self.system:
            self.messages.append({
                "role": "system",
                "content": system
            })

    def __call__(self, prompt: str):
        self.messages.append({
            "role": "user",
            "content": prompt
        })

        completion = client.chat.completions.create(
            model=MODEL,
            temperature=TEMPERATURE,
            messages=self.messages
        )

        result = completion.choices[0].message.content

        self.messages.append({
            "role": "assistant",
            "content": result
        })

        return result


# 🔥 AUTOMATED REACT LOOP (FIXED)
def query(question, system_prompt, max_turns=5):
    bot = Agent(system_prompt)
    next_prompt = question

    for step in range(max_turns):
        print(f"\n🧠 Step {step + 1}")

        result = bot(next_prompt)
        print(result)

        actions = []

        # ✅ Extract only valid actions
        for line in result.split('\n'):
            match = action_re.match(line.strip())
            if match:
                action_name = match.group(1)

                # ✅ Filter only known tools
                if action_name in known_actions:
                    actions.append(match)

        # ✅ Execute action
        if actions:
            action, action_input = actions[0].groups()

            print(f"⚙️ Running: {action}({action_input})")

            observation = known_actions[action](action_input)

            print(f"🔍 Observation: {observation}")

            next_prompt = f"Observation: {observation}"

        else:
            # ✅ Final Answer
            print("\n✅ FINAL ANSWER:\n", result)
            return result

    return "❌ Max turns reached"