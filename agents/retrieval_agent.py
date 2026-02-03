import os
import chromadb
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

def build_collection(data_path, chunk_size, chunk_overlap, embedding_model_name, collection_name):
    # 1. Load PDF
    loader = PyPDFLoader(data_path)
    docs = loader.load()
    
    # 2. Split Text
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    chunks = splitter.split_documents(docs)
    
    # 3. Initialize Chroma and Embeddings
    client = chromadb.Client()
    model = SentenceTransformer(embedding_model_name)
    
    # Create or Get Collection
    collection = client.get_or_create_collection(name=collection_name)
    
    # 4. Add to Vector Store
    for i, chunk in enumerate(chunks):
        embedding = model.encode(chunk.page_content).tolist()
        collection.add(
            ids=[f"id_{i}"],
            embeddings=[embedding],
            documents=[chunk.page_content]
        )
    
    return collection, len(chunks)

class RetrievalAgent:
    def __init__(self, collection, top_k):
        self.collection = collection
        self.top_k = top_k
        # Re-init the same model for querying
        self.embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

    def retrieve(self, query):
        query_embedding = self.embedding_model.encode(query).tolist()
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=self.top_k
        )
        # Flatten results into a single string for the generator
        return "\n".join(results['documents'][0])