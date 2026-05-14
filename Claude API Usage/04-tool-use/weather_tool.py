"""Module 04 — Tool use: define and call a custom tool."""
import os, json
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

tools = [
    {
        "name": "get_weather",
        "description": "Returns the current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name"},
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"], "default": "celsius"},
            },
            "required": ["city"],
        },
    }
]

def get_weather(city: str, unit: str = "celsius") -> dict:
    # Stub — replace with a real API call
    return {"city": city, "temperature": 22, "unit": unit, "condition": "sunny"}

def run(user_message: str):
    messages = [{"role": "user", "content": user_message}]
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )
        if response.stop_reason == "end_turn":
            print(response.content[0].text)
            break
        # Handle tool call
        for block in response.content:
            if block.type == "tool_use":
                result = get_weather(**block.input)
                messages.append({"role": "assistant", "content": response.content})
                messages.append({
                    "role": "user",
                    "content": [{"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(result)}],
                })
                break

if __name__ == "__main__":
    run("What's the weather like in Tokyo?")
