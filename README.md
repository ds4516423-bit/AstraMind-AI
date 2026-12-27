# AstraMind AI

A Streamlit-based AI research assistant assembled from the two code files supplied in this conversation.

## Features
- Gemini-powered AI chat and voice transcription
- Upload and extract content from PDF, DOCX, TXT, CSV, and images
- Local JSON-backed retrieval-augmented generation (RAG)
- Knowledge graph generation and interactive visualization
- Research paper discovery helpers for arXiv and Semantic Scholar
- Chat history utilities and a dark-themed interface

## Project structure
```text
AstraMind_AI_Project/
├── app.py
├── requirements.txt
├── .env.example
├── backend/
│   ├── __init__.py
│   ├── config.py
│   ├── chat_history.py
│   ├── document_processor.py
│   ├── knowledge_graph.py
│   ├── langchain_engine.py
│   ├── rag_pipeline.py
│   └── research_engine.py
├── frontend/
│   └── style.css
└── database/
    ├── chat_history/
    └── local_vector_db/
```

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and replace `YOUR_GEMINI_API_KEY` with your own Gemini API key.
5. Start the app from this project folder:
   ```bash
   streamlit run app.py
   ```

Never commit `.env` or publish your API key. For Streamlit Community Cloud, add `GEMINI_API_KEY` under the app's Secrets settings.

## Important notes
- The Python files extracted from the supplied source were syntax-checked before packaging.
- The Gemini model identifiers and third-party package compatibility still depend on the current provider APIs and your deployment environment; if a provider retires a model identifier, update it in `.env`.
- Uploaded documents, vector data, and chat-history persistence may behave differently on ephemeral cloud deployments. Back up important data.
- This archive contains the files present in the supplied source material plus basic project setup files; it does not include a Gemini API key or trained model files.
