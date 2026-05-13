"""Module 06 — Extended features: streaming, vision, extended thinking, batch."""
import os
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def streaming_demo():
    """Stream tokens in real time instead of waiting for the full response."""
    print("=== Streaming Demo ===")
    with client.messages.stream(
        model="claude-sonnet-4-6",
        max_tokens=256,
        messages=[{"role": "user", "content": "List 5 SRE best practices, one per line."}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
    print("\n")


def vision_demo(image_path: str | None = None):
    """Send an image to Claude for analysis (base64 encoded)."""
    import base64, io, pathlib
    from PIL import Image, ImageDraw, ImageFont

    print("=== Vision Demo ===")
    if image_path and pathlib.Path(image_path).exists():
        data = base64.standard_b64encode(pathlib.Path(image_path).read_bytes()).decode()
        ext = pathlib.Path(image_path).suffix.lstrip(".")
        media_type = f"image/{ext if ext != 'jpg' else 'jpeg'}"
    else:
        # Generate a simple test image with PIL — no external URL needed
        img = Image.new("RGB", (300, 100), color=(30, 30, 80))
        draw = ImageDraw.Draw(img)
        draw.text((20, 35), "SRE Monitoring Dashboard", fill=(255, 255, 100))
        draw.rectangle([10, 10, 290, 90], outline=(100, 200, 255), width=2)
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        data = base64.standard_b64encode(buffer.getvalue()).decode()
        media_type = "image/png"

    content = [
        {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": data}},
        {"type": "text", "text": "Describe what you see in this image in one sentence."},
    ]

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=256,
        messages=[{"role": "user", "content": content}],
    )
    print(response.content[0].text, "\n")


def extended_thinking_demo():
    """Extended thinking lets Claude reason deeply before answering."""
    print("=== Extended Thinking Demo ===")
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=8000,
        thinking={"type": "enabled", "budget_tokens": 5000},
        messages=[
            {
                "role": "user",
                "content": (
                    "Design a high-availability architecture for a payment service "
                    "that must achieve 99.99% uptime. What are the key failure modes?"
                ),
            }
        ],
    )
    for block in response.content:
        if block.type == "thinking":
            print(f"[Thinking — {len(block.thinking)} chars]\n")
        elif block.type == "text":
            print(block.text, "\n")


if __name__ == "__main__":
    streaming_demo()
    vision_demo()
    extended_thinking_demo()
