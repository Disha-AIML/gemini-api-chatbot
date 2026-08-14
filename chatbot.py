import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=api_key)

print("=" * 50)
print("           GEMINI AI CHATBOT")
print("=" * 50)
print("Type 'exit' to close the chatbot.")
print("=" * 50)

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    if not user_input.strip():
        print("Bot: Please enter a message.")
        continue

    try:
        response =client.models.generate_content(
            model="gemini-3.5-flash",
            contents=user_input
        )

        print("\nBot:", response.text)

    except Exception as error:
        print("\nError:", error)
        

