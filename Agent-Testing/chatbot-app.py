from openai import OpenAI
import os
from dotenv import load_dotenv
import streamlit as str  # Web UI Library

load_dotenv()

# 1. Setup the Web Page look
str.set_page_config(page_title="Corporate Assistant", page_icon="🏢")
str.title("🏢 Company Support Bot")
str.caption("Ask me anything about our services, pricing, or hours!")

# 2. Base Rules for the Bot (Company Knowledge Base)
SYSTEM_BEHAVIOR = (
    "You are a helpful customer support agent for 'Mayor Web Solutions'.\n"
    "Our hours: Mon-Fri, 9am - 5pm.\n"
    "Our services: Cloud migration, cybersecurity auditing, and custom software development.\n"
    "Tone: Professional, polite, and brief. If you don't know an answer, ask them to email support@mayorwebsolutions.com."
)

# 3. Initialize OpenAI Client safely
client = OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"), base_url=os.getenv("API_BASE"))

# 4. MEMORY GUARD: Streamlit resets variables on click. This keeps chat history alive in memory.
if "chat_history" not in str.session_state:
    str.session_state.chat_history = [{"role": "system", "content": SYSTEM_BEHAVIOR}]

# 5. UI: Display past chat messages on screen (skipping the hidden system prompt)
for message in str.session_state.chat_history:
    if message["role"] != "system":
        with str.chat_message(message["role"]):
            str.markdown(message["content"])

# 6. INTERACTION: Wait for user input from the chat bubble bar
if user_input := str.chat_input("How can I help you today?"):
    # Display what the user typed immediately
    with str.chat_message("user"):
        str.markdown(user_input)

    # Save user message to memory bank
    str.session_state.chat_history.append({"role": "user", "content": user_input})

    # Call the AI model passing the ENTIRE memory sequence
    try:
        with str.chat_message("assistant"):
            # Streamlit placeholder to make text appear live as it generates
            response_placeholder = str.empty()

            response = client.chat.completions.create(
                model=os.getenv("MODEL"),
                messages=str.session_state.chat_history,
                stream=True,
            )

            # ai_reply = response.choices[0].message.content
            ai_reply = str.write_stream(
                response
            )  # This will stream the response live in the placeholder
            response_placeholder.markdown(ai_reply)

        # Save AI reply to memory bank so it remembers this turn next time
        str.session_state.chat_history.append({
            "role": "assistant",
            "content": ai_reply,
        })

    except Exception as e:
        str.error(f"Connection Error: {e}")
