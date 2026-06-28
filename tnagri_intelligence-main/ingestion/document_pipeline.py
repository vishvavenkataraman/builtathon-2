import os
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

DATA_DIR = "data/pdfs"  # Directory where .txt and .pdf files are stored

def process_documents():
    """Loads all .txt and .pdf files from the data directory and splits them into chunks."""
    documents = []
    
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created '{DATA_DIR}' directory. Please drop your files there.")
        return []

    for file in os.listdir(DATA_DIR):
        file_path = os.path.join(DATA_DIR, file)
        try:
            if file.endswith(".txt"):
                print(f"Loading text document: {file}")
                loader = TextLoader(file_path, encoding="utf-8")
                documents.extend(loader.load())
            elif file.endswith(".pdf"):
                print(f"Loading PDF document: {file}")
                loader = PyPDFLoader(file_path)
                documents.extend(loader.load())
        except Exception as e:
            print(f"Error loading {file}: {e}")

    if not documents:
        print("No documents found in the data directory.")
        return []

    # Chunking optimized for Gemini's context window
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)
    print(f"Processing complete! Extracted {len(chunks)} chunks.")
    return chunks