import os
import json
import math
import numpy as np

from backend.config import VECTOR_PATH


class LocalRAG:
    """
    A lightweight local vector store using JSON.
    Embeddings are computed via Gemini Embedding model.
    """

    def __init__(self, embeddings):
        self.embeddings = embeddings
        self.documents = []
        self._load()

    def _load(self):
        if VECTOR_PATH.exists():
            try:
                with open(VECTOR_PATH, "r", encoding="utf-8") as f:
                    self.documents = json.load(f)
            except Exception:
                self.documents = []
        else:
            self.documents = []

    def _save(self):
        VECTOR_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(VECTOR_PATH, "w", encoding="utf-8") as f:
            json.dump(self.documents, f, ensure_ascii=False, indent=2)

    def add_chunks(self, file_name, chunks):
        for chunk in chunks:
            if not chunk.strip():
                continue
            try:
                vector = self.embeddings.embed_query(chunk)
            except Exception as e:
                print(f"Embedding error: {e}")
                continue

            self.documents.append({
                "source": file_name,
                "text": chunk,
                "embedding": vector,
            })

        self._save()

    @staticmethod
    def _cosine_similarity(a, b):
        a = np.array(a)
        b = np.array(b)
        if a.size == 0 or b.size == 0:
            return 0.0
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-8))

    def search(self, query, top_k=5):
        if not self.documents:
            return []

        try:
            query_vector = self.embeddings.embed_query(query)
        except Exception as e:
            print(f"Query embedding error: {e}")
            return []

        scored = []
        for doc in self.documents:
            emb = doc.get("embedding")
            if not emb:
                continue
            score = self._cosine_similarity(query_vector, emb)
            scored.append((score, doc))

        scored.sort(key=lambda x: x[0], reverse=True)

        results = []
        for score, doc in scored[:top_k]:
            results.append({
                "source": doc.get("source", "Document"),
                "text": doc.get("text", ""),
                "score": score,
            })

        return results


def answer_with_context(chat_model, question, results):
    """
    Generate an answer using retrieved document chunks as context.
    """
    if not results:
        return "No relevant context found in documents."

    context = "\n\n".join([r.get("text", "") for r in results])

    prompt = f"""
    You are an AI research assistant. Answer the user's question using ONLY the provided context.
    If the answer is not in the context, say "I could not find this information in the documents."

    Context:
    {context}

    Question:
    {question}
    """

    try:
        response = chat_model.invoke(prompt)
        return response
    except Exception as e:
        return f"⚠️ Error: {e}"
