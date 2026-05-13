"""Module 01 — API basics: authentication and first message."""
import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude! Tell me one interesting fact."}],
)

print(message.content[0].text)
print(f"\n--- Usage: input={message.usage.input_tokens} output={message.usage.output_tokens} ---")
