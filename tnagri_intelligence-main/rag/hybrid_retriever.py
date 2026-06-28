from langchain.chains import GraphCypherQAChain
from vectorstore.faiss_manager import get_faiss_retriever
from graph.neo4j_loader import get_neo4j_graph
from llm.gemini_client import get_gemini_llm

def retrieve_hybrid_context(query: str) -> dict:
    """Fetches context from both FAISS (semantic) and Neo4j (relational)."""
    llm = get_gemini_llm()
    
    print("\n[Hybrid Engine] Searching Vector Store (Semantic)...")
    try:
        faiss_retriever = get_faiss_retriever()
        vector_docs = faiss_retriever.invoke(query)
        vector_context = "\n".join([doc.page_content for doc in vector_docs])
    except Exception as e:
        print(f"Vector search error: {e}")
        vector_context = "No semantic context found."
        
    print("[Hybrid Engine] Searching Knowledge Graph (Relational)...")
    try:
        graph = get_neo4j_graph()
        graph.refresh_schema() # <-- CRITICAL: Forces LLM to read your exact database nodes
        
        cypher_chain = GraphCypherQAChain.from_llm(
            llm=llm, 
            graph=graph, 
            verbose=False, # <-- Turned off to bypass the LangChain print bug
            allow_dangerous_requests=True,
            validate_cypher=False # <-- Critical: Keep this False!
        )
        
        graph_result = cypher_chain.invoke({"query": query})
        graph_context = graph_result.get("result", "No relational context found.")
    except Exception as e:
        print(f"Graph search error: {e}")
        graph_context = "No relational context found."
        
    return {
        "vector_context": vector_context,
        "graph_context": graph_context
    }