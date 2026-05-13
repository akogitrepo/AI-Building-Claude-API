"""Module 07 — Prompt caching: cache a large system prompt."""
import os, time
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

LARGE_CONTEXT = "This is a large document. " * 500  # ~2500 words placeholder

def ask(question: str, label: str):
    start = time.time()
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        system=[
            {
                "type": "text",
                "text": LARGE_CONTEXT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": question}],
    )
    elapsed = time.time() - start
    usage = response.usage
    print(f"[{label}] {elapsed:.2f}s | cache_read={getattr(usage, 'cache_read_input_tokens', 0)} cache_created={getattr(usage, 'cache_creation_input_tokens', 0)}")
    print(response.content[0].text, "\n")

if __name__ == "__main__":
    ask("Summarise the document in one sentence.", "First call (creates cache)")
    ask("What is the main topic?", "Second call (should hit cache)")
