"""Module 02 — Multi-turn conversations."""
import os
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

conversation = []

def chat(user_input: str) -> str:
    conversation.append({"role": "user", "content": user_input})
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="You are a helpful assistant.",
        messages=conversation,
    )
    reply = response.content[0].text
    conversation.append({"role": "assistant", "content": reply})
    return reply

if __name__ == "__main__":
    print("Multi-turn chat (type 'quit' to exit)\n")
    while True:
        user = input("You: ").strip()
        if user.lower() in ("quit", "exit"):
            break
        print(f"Claude: {chat(user)}\n")
