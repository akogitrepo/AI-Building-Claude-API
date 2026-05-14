# Building with the Anthropic Claude API — Hands-On Course

A practical, module-by-module course for building real applications with the Claude API.  
Each module is a self-contained Python script you can run immediately.

---

## Prerequisites

| Requirement | Version |
|---|---|
| Python | 3.11+ |
| pip / venv | latest |
| Anthropic API Key | [Get one here →](https://console.anthropic.com/) |

---

## Setup (do this once)

### 1. Clone the repo

```bash
git clone https://github.com/allegis-tgs/AI-Building-Claude-API.git
cd AI-Building-Claude-API/Anthropic-Claude-course
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your API key

You need an **Anthropic API key** to run any module.  
Get yours at [console.anthropic.com](https://console.anthropic.com/) → API Keys → Create Key.

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder:

```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxxxxx
```

> **Never commit your `.env` file.** It is already listed in `.gitignore`.

---

## Modules

### Module 01 — API Basics
**File:** `01-api-basics/hello_claude.py`  
Send your first message to Claude and inspect the response and token usage.

```bash
python 01-api-basics/hello_claude.py
```

**What you'll learn:** API authentication, `messages.create()`, reading `content` and `usage`.

---

### Module 02 — Multi-Turn Conversations
**File:** `02-conversations/multi_turn.py`  
Build an interactive chat loop where Claude remembers context across turns.

```bash
python 02-conversations/multi_turn.py
# Type messages and press Enter. Type 'quit' to exit.
```

**What you'll learn:** Maintaining conversation history, stateless API design, multi-turn message structure.

---

### Module 03 — Prompt Engineering
**File:** `03-prompt-engineering/prompt_engineering.py`  
Explore the core techniques that shape Claude's output quality and style.

```bash
python 03-prompt-engineering/prompt_engineering.py
```

**What you'll learn:** System prompts, few-shot examples, chain-of-thought reasoning, temperature control.

---

### Module 04 — Tool Use (Function Calling)
**File:** `04-tool-use/weather_tool.py`  
Define a custom tool and let Claude decide when and how to call it.

```bash
python 04-tool-use/weather_tool.py
```

**What you'll learn:** Tool definitions, `tool_use` blocks, handling tool results, agentic loops.

---

### Module 05 — RAG (Retrieval-Augmented Generation)
**File:** `05-rag/rag_demo.py`  
Ground Claude's answers in your own documents using BM25 keyword search.

```bash
python 05-rag/rag_demo.py
```

**What you'll learn:** Building a knowledge base, BM25 retrieval, context injection, grounded answers.

---

### Module 06 — Extended Features
**File:** `06-extended-features/extended_features.py`  
Three advanced capabilities in one script: streaming, vision, and extended thinking.

```bash
python 06-extended-features/extended_features.py
```

**What you'll learn:**
- **Streaming** — receive tokens in real time with `messages.stream()`
- **Vision** — send images to Claude for analysis (base64 encoded)
- **Extended Thinking** — deep reasoning with a configurable thinking budget

---

### Module 07 — Prompt Caching
**File:** `07-prompt-caching/caching_demo.py`  
Cache large system prompts to reduce latency and cost on repeated calls.

```bash
python 07-prompt-caching/caching_demo.py
```

**What you'll learn:** `cache_control` headers, cache creation vs cache read tokens, when caching helps most.

---

### Module 08 — MCP (Model Context Protocol)
**File:** `08-mcp/mcp_demo.py`  
Connect Claude to external tools and services via the MCP standard protocol.

```bash
python 08-mcp/mcp_demo.py
```

**What you'll learn:** MCP client sessions, dynamic tool discovery, calling MCP servers from Claude.

> To use with a real MCP server, uncomment the last line and point it at your server script.

---

### Module 09 — Autonomous Agents
**File:** `09-agents/agent_demo.py`  
Build a self-directing SRE agent that investigates services and creates incident tickets.

```bash
python 09-agents/agent_demo.py
```

**What you'll learn:** Agentic loops, multi-step tool use, task decomposition, autonomous decision-making.

---

## Run All Modules at Once

```bash
python 01-api-basics/hello_claude.py
python 03-prompt-engineering/prompt_engineering.py
python 04-tool-use/weather_tool.py
python 05-rag/rag_demo.py
python 06-extended-features/extended_features.py
python 07-prompt-caching/caching_demo.py
python 08-mcp/mcp_demo.py
python 09-agents/agent_demo.py
# Module 02 is interactive — run separately:
python 02-conversations/multi_turn.py
```

---

## Project Structure

```
Anthropic-Claude-course/
├── .env.example                        # Copy to .env and add your API key
├── requirements.txt                    # All Python dependencies
├── 01-api-basics/
│   └── hello_claude.py                 # First API call
├── 02-conversations/
│   └── multi_turn.py                   # Interactive chat loop
├── 03-prompt-engineering/
│   └── prompt_engineering.py           # System prompts, few-shot, CoT
├── 04-tool-use/
│   └── weather_tool.py                 # Function calling
├── 05-rag/
│   └── rag_demo.py                     # Retrieval-augmented generation
├── 06-extended-features/
│   └── extended_features.py            # Streaming, vision, thinking
├── 07-prompt-caching/
│   └── caching_demo.py                 # Prompt caching
├── 08-mcp/
│   └── mcp_demo.py                     # Model Context Protocol
└── 09-agents/
    └── agent_demo.py                   # Autonomous agent
```

---

## Troubleshooting

**`ANTHROPIC_API_KEY` not found**  
Make sure you copied `.env.example` to `.env` and added your real key.

**`ModuleNotFoundError`**  
Make sure your virtual environment is active and you ran `pip install -r requirements.txt`.

**`AuthenticationError`**  
Your API key is invalid or expired. Generate a new one at [console.anthropic.com](https://console.anthropic.com/).

**`PermissionError` on Module 08 (MCP)**  
MCP requires a running server. The demo runs in explanation mode by default — no server needed to learn the pattern.

---

## Resources

- [Anthropic API Docs](https://docs.anthropic.com)
- [Claude Model Overview](https://docs.anthropic.com/en/docs/about-claude/models)
- [Prompt Engineering Guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Tool Use Guide](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)
- [MCP Documentation](https://modelcontextprotocol.io)
