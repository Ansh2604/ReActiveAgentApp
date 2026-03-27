from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Model Configuration
MODEL = "gpt-5.1"
TEMPERATURE = 0

# ✅ ADD THIS (missing in your case)
MAX_ITERATIONS = 5