"""Module 09 — Agents: autonomous agent with tools, memory, and a task loop."""
import os, json, datetime
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

# ── Tool definitions ──────────────────────────────────────────────────────────

TOOLS = [
    {
        "name": "check_service_health",
        "description": "Check the health status of a named service.",
        "input_schema": {
            "type": "object",
            "properties": {
                "service": {"type": "string", "description": "Service name (e.g. api, db, cache)"}
            },
            "required": ["service"],
        },
    },
    {
        "name": "get_metrics",
        "description": "Retrieve current metrics for a service (CPU, memory, error rate).",
        "input_schema": {
            "type": "object",
            "properties": {
                "service": {"type": "string"},
                "metric": {"type": "string", "enum": ["cpu", "memory", "error_rate", "latency"]},
            },
            "required": ["service", "metric"],
        },
    },
    {
        "name": "create_incident",
        "description": "Create an incident ticket when a problem is detected.",
        "input_schema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "severity": {"type": "string", "enum": ["P1", "P2", "P3"]},
                "description": {"type": "string"},
            },
            "required": ["title", "severity", "description"],
        },
    },
]

# ── Tool implementations (stubs — replace with real integrations) ─────────────

def check_service_health(service: str) -> dict:
    statuses = {"api": "degraded", "db": "healthy", "cache": "healthy"}
    return {"service": service, "status": statuses.get(service, "unknown"), "checked_at": datetime.datetime.utcnow().isoformat()}


def get_metrics(service: str, metric: str) -> dict:
    data = {
        "api":   {"cpu": 78, "memory": 65, "error_rate": 4.2, "latency": 820},
        "db":    {"cpu": 30, "memory": 45, "error_rate": 0.1, "latency": 12},
        "cache": {"cpu": 10, "memory": 30, "error_rate": 0.0, "latency": 2},
    }
    value = data.get(service, {}).get(metric, 0)
    return {"service": service, "metric": metric, "value": value}


def create_incident(title: str, severity: str, description: str) -> dict:
    incident_id = f"INC-{abs(hash(title)) % 10000:04d}"
    print(f"  [INCIDENT CREATED] {incident_id} | {severity} | {title}")
    return {"incident_id": incident_id, "status": "created", "severity": severity}


TOOL_MAP = {
    "check_service_health": check_service_health,
    "get_metrics": get_metrics,
    "create_incident": create_incident,
}

# ── Agent loop ────────────────────────────────────────────────────────────────

def run_agent(task: str, max_steps: int = 10):
    print(f"Task: {task}\n{'─' * 50}")
    messages = [{"role": "user", "content": task}]
    system = (
        "You are an autonomous SRE agent. Investigate the services using available tools. "
        "If you find a problem, create an incident. Think step by step and use tools as needed. "
        "When your investigation is complete, provide a summary."
    )

    for step in range(max_steps):
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            system=system,
            tools=TOOLS,
            messages=messages,
        )

        if response.stop_reason == "end_turn":
            print(f"\nAgent complete (step {step + 1}):")
            print(response.content[0].text)
            break

        # Process tool calls
        messages.append({"role": "assistant", "content": response.content})
        tool_results = []

        for block in response.content:
            if block.type == "tool_use":
                print(f"  [{step + 1}] {block.name}({json.dumps(block.input)})")
                result = TOOL_MAP[block.name](**block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(result),
                })

        if tool_results:
            messages.append({"role": "user", "content": tool_results})
    else:
        print("Max steps reached.")


if __name__ == "__main__":
    run_agent("Check all services (api, db, cache). Investigate any issues and create incidents if needed.")
