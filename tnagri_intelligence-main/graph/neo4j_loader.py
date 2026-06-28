from langchain_community.graphs import Neo4jGraph
from config.config import NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD

def get_neo4j_graph():
    """Initializes and returns the Neo4j Graph connection."""
    return Neo4jGraph(
        url=NEO4J_URI,
        username=NEO4J_USERNAME,
        password=NEO4J_PASSWORD,
        database=None  # Default database name; adjust if using a different one
    )

def push_to_neo4j(graph_documents):
    """Pushes extracted graph documents (nodes/edges) to Neo4j."""
    graph = get_neo4j_graph()
    # include_source=True links the graph nodes back to the original text chunk
    graph.add_graph_documents(graph_documents, baseEntityLabel=True, include_source=True)