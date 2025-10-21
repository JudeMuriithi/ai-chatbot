import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chat():
    print("🤖 Simple AI Chatbot (type 'exit' to quit)")
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        response = client.chat.completions.create(
            model="gpt-4o-mini",  # or "gpt-3.5-turbo" if you prefer
            messages=[
                {"role": "system", "content": "You are a friendly AI chatbot."},
                {"role": "user", "content": user_input}
            ]
        )

        print("Bot:", response.choices[0].message.content)

if __name__ == "__main__":
    chat()
