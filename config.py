import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
CONFIDENCE_THRESHOLD = int(os.getenv("CONFIDENCE_THRESHOLD", "7"))

SITES = {
    "saucedemo": "https://www.saucedemo.com",
    "automationexercise": "https://automationexercise.com"
}

HEALING_LOG_FILE = "healing_log.json"