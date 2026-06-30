from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

memory = []

print("Chatbot ready! Type 'quit' to exit.\n")

while True:
    user = input("You: ").strip()

    if not user:
        print("Please type something!\n")
        continue

    if user.lower() == "quit":
        break

    memory.append({"role": "user", "content": user})

    if len(memory) > 20:
        memory = memory[2:]

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=memory
    )

    bot = response.choices[0].message.content
    print(f"Bot: {bot}\n")

    memory.append({"role": "assistant", "content": bot})