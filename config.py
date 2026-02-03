import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# General config
DATA_PATH = r"C:\Users\ossam\OneDrive\Documents\LLM Projects\llm evaluation\Research Report .pdf"
MODEL_ID = "gemini-2.5-flash"
CHUNK_SIZE = 700
CHUNK_OVERLAP = 150
TOP_K = 3
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
COLLECTION_NAME = "rag_knowledge_base"
