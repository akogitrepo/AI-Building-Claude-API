"""Module 03 — Prompt engineering: system prompts, few-shot, chain-of-thought."""
import os
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def basic_system_prompt():
    """Demonstrate how a system prompt shapes Claude's persona and behavior."""
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        system="You are a senior SRE engineer. Answer concisely using bullet points. Always mention reliability implications.",
        messages=[{"role": "user", "content": "What should I monitor for a Python web service?"}],
    )
    print("=== System Prompt Demo ===")
    print(response.content[0].text, "\n")


def few_shot_example():
    """Few-shot prompting: show Claude examples before asking the real question."""
    messages = [
        {"role": "user", "content": "Classify: 'Server is down'"},
        {"role": "assistant", "content": "Category: INCIDENT | Severity: P1"},
        {"role": "user", "content": "Classify: 'Disk usage at 60%'"},
        {"role": "assistant", "content": "Category: WARNING | Severity: P3"},
        {"role": "user", "content": "Classify: 'CPU spike to 95% for 10 minutes'"},
    ]
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=128,
        messages=messages,
    )
    print("=== Few-Shot Demo ===")
    print(response.content[0].text, "\n")


def chain_of_thought():
    """Ask Claude to reason step-by-step before giving a final answer."""
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="Think step by step before answering. Show your reasoning, then give a final answer after '### Answer:'.",
        messages=[
            {
                "role": "user",
                "content": (
                    "Our API has a P99 latency of 800ms. SLO is 500ms. "
                    "We have 1M requests/day. How many requests are violating the SLO?"
                ),
            }
        ],
    )
    print("=== Chain-of-Thought Demo ===")
    print(response.content[0].text, "\n")


def temperature_comparison():
    """Show how temperature affects creativity vs determinism."""
    prompt = "Give me a one-sentence tagline for a cloud monitoring product."
    for temp in [0.0, 1.0]:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=128,
            temperature=temp,
            messages=[{"role": "user", "content": prompt}],
        )
        print(f"=== Temperature={temp} ===")
        print(response.content[0].text, "\n")


if __name__ == "__main__":
    basic_system_prompt()
    few_shot_example()
    chain_of_thought()
    temperature_comparison()
