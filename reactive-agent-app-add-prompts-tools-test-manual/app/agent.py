from openai import OpenAI
from app.config import OPENAI_API_KEY, MODEL, TEMPERATURE

client = OpenAI(api_key=OPENAI_API_KEY)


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
        # Add user input
        self.messages.append({
            "role": "user",
            "content": prompt
        })

        # Call LLM
        completion = client.chat.completions.create(
            model=MODEL,
            temperature=TEMPERATURE,
            messages=self.messages
        )

        result = completion.choices[0].message.content

        # Store response
        self.messages.append({
            "role": "assistant",
            "content": result
        })

        return result