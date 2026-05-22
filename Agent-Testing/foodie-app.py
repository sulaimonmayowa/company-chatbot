from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Input Variables
no_recipes = input("No of recipes (for example, 5): ")

ingredients = input("List of Ingredients (for example, chicken, rice, tomato): ")

filter = input("Dietary Filter (for example, vegan, gluten-free, none): ")

# Constants
prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, List all the ingredients used, no {filter}: "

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
            {"role": "user", "content": prompt},
        ],
    )
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Error: {e}")
