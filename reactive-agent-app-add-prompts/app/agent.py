from openai import OpenAI
from app.config import OPENAI_API_KEY, MODEL, TEMPERATURE

# Initialize OpenAI client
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
        # Add user message
        self.messages.append({
            "role": "user",
            "content": prompt
        })

        # Get response
        result = self.execute()

        # Store assistant response
        self.messages.append({
            "role": "assistant",
            "content": result
        })

        return result

    def execute(self):
        completion = client.chat.completions.create(
            model=MODEL,
            temperature=TEMPERATURE,
            messages=self.messages
        )

        return completion.choices[0].message.content