import time
import json
from llm.gemini_client import get_gemini_llm
from graph.neo4j_loader import push_to_neo4j
from langchain_community.graphs.graph_document import GraphDocument, Node, Relationship
from ingestion.document_pipeline import process_documents

def extract_json_from_text(text: str) -> str:
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    return text.strip()

def build_and_store_graph():
    chunks = process_documents()
    if not chunks:
        print("No chunks to process.")
        return

    llm = get_gemini_llm()

    prompt_template = """
    Extract key agricultural entities and relationships from the text below.
    You MUST return ONLY valid JSON in the exact structure below. Do not include any conversational text.
    
    {
        "entities": [
            {
                "node_1_id": "Name of primary entity (e.g., 'Uzhavan App')",
                "node_1_type": "Type of entity (e.g., 'Application', 'Crop')",
                "node_2_id": "Name of target entity (e.g., 'Farmer', 'Subsidy')",
                "node_2_type": "Type of target entity",
                "relationship": "RELATIONSHIP_IN_UPPERCASE (e.g., 'REQUIRES', 'FUNDS')"
            }
        ]
    }
    
    Text to process:
    {text}
    """

    print(f"\nStarting Pure JSON Graph Extraction for {len(chunks)} chunks...")
    
    for i, chunk in enumerate(chunks):
        print(f"\nProcessing chunk {i + 1} of {len(chunks)}...")
        
        try:
            formatted_prompt = prompt_template.replace("{text}", chunk.page_content)
            response = llm.invoke(formatted_prompt)
            
            raw_json = extract_json_from_text(response.content)
            data = json.loads(raw_json)
            
            if "entities" in data and data["entities"]:
                nodes_dict = {}
                relationships = []
                
                for item in data["entities"]:
                    n1 = Node(id=item["node_1_id"], type=item["node_1_type"])
                    n2 = Node(id=item["node_2_id"], type=item["node_2_type"])
                    
                    nodes_dict[item["node_1_id"]] = n1
                    nodes_dict[item["node_2_id"]] = n2
                    
                    rel = Relationship(source=n1, target=n2, type=item["relationship"])
                    relationships.append(rel)
                
                # Push ONCE per chunk, completely outside the loop
                graph_docs = [GraphDocument(nodes=list(nodes_dict.values()), relationships=relationships, source=chunk)]
                push_to_neo4j(graph_docs)
                print(f"Successfully pushed chunk {i + 1} to Neo4j.")
            else:
                print(f"No relationships found in chunk {i + 1}.")
                
            time.sleep(5)
            
        except json.JSONDecodeError:
            print(f"Failed to parse JSON for chunk {i + 1}. Skipping.")
            time.sleep(5)
        except Exception as e:
            print(f"Error processing chunk {i + 1}: {e}")
            print("Pausing for 60 seconds just in case of rate limits...")
            time.sleep(60)

    print("\nGraph Construction Complete! Open Neo4j Aura to view your nodes.")

if __name__ == "__main__":
    build_and_store_graph()