from flask import Blueprint, request, jsonify
from google import genai
from config import *
from agents.retrieval_agent import RetrievalAgent, build_collection
from agents.generation_agent import GenerationAgent
from agents.judge_agent import JudgeAgent
from agents.metrics_agent import MetricsAgent

rag_api = Blueprint("rag_api", __name__)

# --------- INIT ONCE ---------
client = genai.Client(api_key=GEMINI_API_KEY)

collection, _ = build_collection(
    DATA_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    EMBEDDING_MODEL,
    COLLECTION_NAME
)

retriever = RetrievalAgent(collection, TOP_K)
generator = GenerationAgent(client, MODEL_ID)
judge = JudgeAgent(client, MODEL_ID)
metrics_agent = MetricsAgent()

# --------- ROUTE ---------
@rag_api.route("/rag", methods=["POST"])
def rag_pipeline():
    data = request.json
    query = data.get("query")
    ground_truth = data.get("ground_truth")

    if not query:
        return jsonify({"error": "Query is required"}), 400

    # 1. Retrieval Agent
    context = retriever.retrieve(query)

    # 2. Generation Agent
    answer = generator.generate(query, context)

    # 3. Judge Agent
    judge_scores = judge.evaluate(query, answer, context)

    # 4. Metrics Agent (optional)
    metric_scores = {}
    if ground_truth:
        metric_scores = metrics_agent.evaluate_bleu_rouge(answer, ground_truth)

    return jsonify({
        "query": query,
        "context": context,
        "answer": answer,
        "judge": judge_scores,
        "metrics": metric_scores
    })
