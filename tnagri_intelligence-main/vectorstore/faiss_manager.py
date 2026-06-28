import os
from langchain_community.vectorstores import FAISS
from llm.gemini_client import get_gemini_embeddings
from ingestion.document_pipeline import process_documents

FAISS_INDEX_PATH = "data/faiss_index"

def build_and_store_faiss():
    print("Loading documents for Vector Embeddings...")
    chunks = process_documents()
    
    if not chunks:
        print("No chunks found. Cannot build FAISS index.")
        return

    print(f"Generating embeddings for {len(chunks)} chunks... (This is usually very fast)")
    embeddings = get_gemini_embeddings()
    
    # Create the FAISS vector store
    vectorstore = FAISS.from_documents(chunks, embeddings)
    
    # Save it locally so we don't have to re-embed every time
    vectorstore.save_local(FAISS_INDEX_PATH)
    print(f"FAISS Vector Store successfully saved to {FAISS_INDEX_PATH}!")

def get_faiss_retriever():
    """Loads the saved FAISS index and returns it as a retriever."""
    if not os.path.exists(os.path.join(FAISS_INDEX_PATH, "index.faiss")):
        raise FileNotFoundError("FAISS index not found. Please run build_and_store_faiss() first.")
        
    embeddings = get_gemini_embeddings()
    vectorstore = FAISS.load_local(
        FAISS_INDEX_PATH, 
        embeddings, 
        allow_dangerous_deserialization=True # Required for local FAISS loading in LangChain
    )
    return vectorstore.as_retriever(search_kwargs={"k": 3}) # Retrieve top 3 most relevant chunks

if __name__ == "__main__":
    build_and_store_faiss()