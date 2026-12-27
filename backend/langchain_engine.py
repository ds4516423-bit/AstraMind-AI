import os
from google import genai

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)

from backend.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    GEMINI_EMBEDDING_MODEL,
)

from backend.rag_pipeline import LocalRAG


def configure_api_key(api_key=None):
    key = api_key or GEMINI_API_KEY
    if not key:
        raise ValueError("Gemini API key is missing. Check your .env file.")
    os.environ["GOOGLE_API_KEY"] = key
    return key


def get_chat_model(api_key=None):
    key = configure_api_key(api_key)
    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=key,
        temperature=0.3,
        max_output_tokens=4096,
        convert_system_message_to_human=True,
    )


def get_embeddings(api_key=None):
    key = configure_api_key(api_key)
    return GoogleGenerativeAIEmbeddings(
        model=GEMINI_EMBEDDING_MODEL,
        google_api_key=key,
    )


def get_gemini_client(api_key=None):
    key = configure_api_key(api_key)
    return genai.Client(api_key=key)


def get_resources(api_key=None):
    key = configure_api_key(api_key)

    chat_model = get_chat_model(key)
    embeddings = get_embeddings(key)
    gemini_client = get_gemini_client(key)

    rag = LocalRAG(embeddings=embeddings)

    return chat_model, embeddings, gemini_client, rag
