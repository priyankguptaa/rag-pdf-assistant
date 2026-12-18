from pathlib import Path

from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from backend.config import settings

CHROMA_PATH = Path("data/chroma_db")
COLLECTION_NAME = "rag_documents"

def get_embedding():
    return GoogleGenerativeAIEmbeddings(
        model= "gemini-embedding-001",
        google_api_key= settings.GEMINI_API_KEY
    )

def get_vector_store():
    embeddings = get_embedding()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_PATH)
    )

    return vector_store

def store_documents(chunks):
    vector_store = get_vector_store()

    vector_store.add_documents(chunks)

    return vector_store

def search_documents(query:str,k:int = 4):
    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query=query,
        k = k
    )
    return results