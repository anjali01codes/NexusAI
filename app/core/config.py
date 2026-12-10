import os
from dotenv import load_dotenv

load_dotenv()

MODEL_PATH = os.getenv("QWEN_MODEL_PATH")

if not MODEL_PATH:
    raise ValueError(
        "QWEN_MODEL_PATH is missing. "
        "Please configure it in your .env file."
    )