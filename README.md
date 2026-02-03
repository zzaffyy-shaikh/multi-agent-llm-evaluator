# Multi-Agent RAG System

A professional Retrieval-Augmented Generation (RAG) system using Google's Gemini 1.5 Flash, capable of retrieving context, generating answers, and self-evaluating response quality using an LLM-as-a-Judge agent.

## Features

-   **Multi-Agent Architecture**:
    -   **Retrieval Agent**: vector-based search using `chromadb` and `sentence-transformers`.
    -   **Generation Agent**: Answers queries using Gemini 1.5.
    -   **Judge Agent**: Evaluates the answer's faithfulness and relevance.
-   **Modern UI**: A responsive, dark-mode web interface built with Flask and Vanilla CSS/JS.
-   **Extensible**: Modular design allowed for easy addition of new metrics or data sources.

## Tech Stack

-   **Frontend**: HTML5, CSS3 (Modern/Glassmorphism), JavaScript (Vanilla)
-   **Backend**: Flask (Python)
-   **LLM**: Google Gemini 1.5 Flash
-   **Vector DB**: ChromaDB
-   **Embeddings**: `all-MiniLM-L6-v2` (SentenceTransformers)

## Setup

1.  **Clone the repository**
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Environment Variables**:
    Create a `.env` file in the root directory:
    ```env
    GEMINI_API_KEY=your_api_key_here
    ```
4.  **Run the Application**:
    ```bash
    python app.py
    ```
5.  **Access the UI**:
    Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Project Structure

```
├── agents/             # Logic for Retrieval, Generation, and Judge agents
├── api/                # Flask Blueprints
├── static/             # CSS and JS files
├── templates/          # HTML templates
├── app.py              # Main Flask application entry point
├── config.py           # Configuration management
├── main.py             # CLI version of the app
└── requirements.txt    # Project dependencies
```

## Screenshots

*(Add screenshots here after running the app)*
