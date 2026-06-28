from llm.gemini_client import get_gemini_llm
from rag.hybrid_retriever import retrieve_hybrid_context
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def generate_answer(user_query: str) -> str:
     """
    Synthesizes dual-context from Vector DB (semantic) and Graph DB (relational).
    
    This function acts as the Orchestration Layer:
    1. Fetches semantic chunks via FAISS retriever.
    2. Executes Cypher queries on Neo4j for relational entity validation.
    3. Merges contexts and invokes the LLM for grounded inference.
    
    Args:
        user_query (str): The natural language question provided by the user.
        
    Returns:
        str: A clean, contextually grounded response derived from the knowledge base.
    """
    
    # 1. Fetch the dual context

     contexts = retrieve_hybrid_context(user_query)
    
    # 2. Prepare the strict synthesis prompt
     prompt_template = ChatPromptTemplate.from_messages([
        ("system", """You are an expert AI assistant for TNAgri Intelligence, helping farmers and agribusiness owners navigate Tamil Nadu government agricultural schemes.
        
        You will be provided with context from two sources:
        1. Semantic Context (from raw document text)
        2. Knowledge Graph Context (from extracted entity relationships)
        
        Your instructions:
        - Answer the user's question USING ONLY the provided contexts.
        - If the answer is not contained in the context, politely state that you do not have the information in your current database. Do not hallucinate outside knowledge.
        - Combine both contexts seamlessly into a clear, professional, and easy-to-read response.
        """),
        ("user", """
        Question: {question}
        
        === Semantic Context ===
        {vector_context}
        
        === Knowledge Graph Context ===
        {graph_context}
        """)
    ])
    
    # 3. Build the LangChain generation pipeline
     llm = get_gemini_llm()
     output_parser = StrOutputParser()
    
     chain = prompt_template | llm | output_parser
    
    # 4. Generate the final response
     print("[Hybrid Engine] Synthesizing final answer...")
     final_answer = chain.invoke({
        "question": user_query,
        "vector_context": contexts["vector_context"],
        "graph_context": contexts["graph_context"]
    })
    
     return final_answer

if __name__ == "__main__":
    # A quick test to verify the engine works locally
    print("\n--- TNAgri Intelligence Backend Test ---")
    test_query = "What is the Uzhavan App used for?" # Or change this to something relevant to your .txt file
    response = generate_answer(test_query)
    print("\n--- Final Answer ---")
    print(response)