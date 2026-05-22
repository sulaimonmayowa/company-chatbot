from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Input Variables (using 'diet_filter' instead of 'filter')
no_recipes = input("No of recipes (for example, 5): ")
ingredients = input("List of Ingredients (for example, chicken, rice, tomato): ")
diet_filter = input(
    "Dietary Filter (for example, vegan, gluten-free, or type 'none'): "
)

# 1. Cleanly handle the dietary filter logic
if diet_filter.lower() == "none" or diet_filter.strip() == "":
    filter_instruction = "No specific dietary restrictions apply."
else:
    filter_instruction = (
        f"The recipes must strictly follow this dietary rule: {diet_filter}."
    )

# 2. Give the AI a specific role
SYSTEM_ROLE = "You are an expert chef who creates clear, easy-to-follow recipes."

# 3. Create a clean, unconfusing prompt
user_prompt = (
    f"Show me {no_recipes} recipes that use some or all of these ingredients: {ingredients}.\n"
    f"{filter_instruction}\n"
    f"For each recipe, include a title, preparation time, and a bulleted list of ingredients."
)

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
            {
                "role": "system",
                "content": SYSTEM_ROLE,
            },  # Added the professional persona
            {"role": "user", "content": user_prompt},
        ],
    )
    print("\n--- YOUR RECIPES ---")
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Error: {e}")
