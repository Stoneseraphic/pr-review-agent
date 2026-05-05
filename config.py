import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MODEL = "gpt-5.3"
MAX_TOKENS = 2000
TEMPERATURE = 0.2
