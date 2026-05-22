from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Constants
SYSTEM_PROMPT = "You are a biology teacher for highschool students"
USER_PROMPT = "Define Photosynthesis in simple terms, and give it importance"

# Validate required environment variables
required_vars = ["OPENROUTER_API_KEY", "API_BASE", "MODEL"]
missing_vars = [var for var in required_vars if not os.getenv(var)]
if missing_vars:
    raise ValueError(f"Missing environment variables: {', '.join(missing_vars)}")

# Configure OpenAI service client
client = OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"), base_url=os.getenv("API_BASE"))

try:
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": USER_PROMPT},
        ],
    )
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Error: {e}")
