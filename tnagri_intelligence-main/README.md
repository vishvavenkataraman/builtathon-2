
> An enterprise-grade Hybrid GraphRAG application for Tamil Nadu agricultural intelligence, leveraging Gemini 2.5, Neo4j, and FAISS.

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Neo4j](https://img.shields.io/badge/Neo4j-GraphDB-45B8AC?logo=neo4j&logoColor=white)](https://neo4j.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Gemini-AI-8E75B2?logo=google-gemini&logoColor=white)](https://ai.google.dev/)

TNAgri Intelligence eliminates AI hallucinations by combining the semantic breadth of **Vector Search** with the deterministic structural precision of **Knowledge Graphs**. It is designed to provide verifiable, context-aware information regarding agricultural schemes, market trends, and farming practices in Tamil Nadu.

## 🏗️ Architecture
We utilize a dual-engine retrieval system. When a user asks a query, the system simultaneously traverses the Knowledge Graph for entity relationships and performs vector similarity search for semantic context. The results are synthesized by Gemini into a grounded, factual response.

```mermaid
flowchart LR
    U[User Query] --> S[Streamlit UI]
    S -->|Semantic Search| V[FAISS Vector Store]
    S -->|Entity Traversal| G[Neo4j Knowledge Graph]
    V -->|Context| H[Hybrid Synthesis]
    G -->|Logic| H
    H -->|Prompting| L[Gemini 2.5 Flash]
    L -->|Final Answer| S
