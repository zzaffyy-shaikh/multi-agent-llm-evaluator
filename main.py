import json
from google import genai
from config import GEMINI_API_KEY, MODEL_ID, DATA_PATH, CHUNK_SIZE, CHUNK_OVERLAP, EMBEDDING_MODEL, COLLECTION_NAME, TOP_K

from agents.retrieval_agent import RetrievalAgent, build_collection
from agents.generation_agent import GenerationAgent
from agents.judge_agent import JudgeAgent
from agents.metrics_agent import MetricsAgent

# Initialize client
client = genai.Client(api_key=GEMINI_API_KEY)

# Build retrieval collection
collection, n_chunks = build_collection(DATA_PATH, CHUNK_SIZE, CHUNK_OVERLAP, EMBEDDING_MODEL, COLLECTION_NAME)
retriever = RetrievalAgent(collection, top_k=TOP_K)
generator = GenerationAgent(client, MODEL_ID)
judge = JudgeAgent(client, MODEL_ID)
metrics_agent = MetricsAgent()

print(f"RAG system ready with {n_chunks} chunks in collection.\n")

# CLI Loop
history = []
while True:
    query = input("\nYou: ")
    if query.lower() in ["exit", "quit"]:
        break
    ground_truth = input("Ground truth (optional): ").strip() or None

    context = retriever.retrieve(query)
    answer = generator.generate(query, context)
    print("\n--- AI Answer ---")
    print(answer)

    judge_metrics = judge.evaluate(query, answer, context)
    print("\n--- Judge Metrics ---")
    print(json.dumps(judge_metrics, indent=2))

    metric_scores = metrics_agent.evaluate_bleu_rouge(answer, ground_truth)
    if metric_scores:
        print("\n--- BLEU / ROUGE ---")
        print(json.dumps(metric_scores, indent=2))

    history.append({
        "query": query,
        "context": context,
        "answer": answer,
        "ground_truth": ground_truth,
        "judge_metrics": judge_metrics,
        "bleu_rouge": metric_scores
    })

# Save
with open("multi_agent_rag_history.json","w",encoding="utf-8") as f:
    json.dump(history, f, indent=2)
print("\nSession saved!")
