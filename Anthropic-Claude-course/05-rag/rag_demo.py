"""Module 05 — RAG: retrieval-augmented generation with BM25 keyword search."""
import os
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi
import anthropic

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

# Sample knowledge base — replace with real docs or load from files
DOCUMENTS = [
    "Prometheus scrapes metrics from exporters every 15 seconds by default.",
    "Grafana dashboards visualize time-series data from Prometheus and other sources.",
    "An SLO (Service Level Objective) defines the target reliability for a service.",
    "Error budgets are calculated as 1 minus the SLO percentage.",
    "PagerDuty routes alerts to on-call engineers based on escalation policies.",
    "Kubernetes liveness probes restart containers that fail health checks.",
    "Distributed tracing with Jaeger tracks requests across microservices.",
    "Log aggregation in the ELK stack uses Logstash to parse and index log data.",
    "Mean Time To Recovery (MTTR) measures how quickly incidents are resolved.",
    "Canary deployments route a small percentage of traffic to the new version first.",
]


def build_index(docs: list[str]):
    tokenized = [doc.lower().split() for doc in docs]
    return BM25Okapi(tokenized)


def retrieve(query: str, docs: list[str], bm25, top_k: int = 3) -> list[str]:
    scores = bm25.get_scores(query.lower().split())
    ranked = sorted(range(len(docs)), key=lambda i: scores[i], reverse=True)
    return [docs[i] for i in ranked[:top_k]]


def rag_query(question: str):
    bm25 = build_index(DOCUMENTS)
    context_docs = retrieve(question, DOCUMENTS, bm25)
    context = "\n".join(f"- {d}" for d in context_docs)

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        system=(
            "You are a helpful SRE assistant. Answer questions using ONLY the context provided. "
            "If the answer is not in the context, say 'I don't have that information.'"
        ),
        messages=[
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {question}",
            }
        ],
    )
    print(f"Question: {question}")
    print(f"Retrieved context:\n{context}")
    print(f"\nAnswer: {response.content[0].text}\n")
    print(f"--- Usage: input={response.usage.input_tokens} output={response.usage.output_tokens} ---\n")


if __name__ == "__main__":
    rag_query("How are error budgets calculated?")
    rag_query("How does Kubernetes handle unhealthy containers?")
    rag_query("What is canary deployment?")
