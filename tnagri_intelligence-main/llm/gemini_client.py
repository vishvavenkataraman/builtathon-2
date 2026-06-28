import requests
from typing import List
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.embeddings import Embeddings
from config.config import GOOGLE_API_KEY

class BulletproofGeminiEmbeddings(Embeddings):
    """Custom LangChain-compatible wrapper pointing to the active 2026 model."""
    def __init__(self):
        # Pointing to the new active model endpoint
        self.api_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent?key={GOOGLE_API_KEY}"

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return [self.embed_query(text) for text in texts]

    def embed_query(self, text: str) -> List[float]:
        payload = {
            "model": "models/gemini-embedding-001",
            "content": {"parts": [{"text": text}]}
        }
        response = requests.post(self.api_url, json=payload)
        
        if response.status_code != 200:
            raise ValueError(f"API Error: {response.text}")
            
        return response.json()["embedding"]["values"]

def get_gemini_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",  # Updated to the latest active model
        google_api_key=GOOGLE_API_KEY,
        temperature=0.1,  
    )

def get_gemini_embeddings():
    return BulletproofGeminiEmbeddings()