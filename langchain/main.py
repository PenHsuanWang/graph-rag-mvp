import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_community.graphs import Neo4jGraph
from neo4j.exceptions import ServiceUnavailable

app = FastAPI(title="GraphRAG MVP API", description="API for connecting LangChain with Neo4j")

# Dependency to get Neo4j Graph
def get_graph():
    neo4j_uri = os.environ.get("NEO4J_URI", "bolt://neo4j:7687")
    neo4j_user = os.environ.get("NEO4J_USERNAME", "neo4j")
    neo4j_password = os.environ.get("NEO4J_PASSWORD", "graph_dev_pwd")
    
    try:
        graph = Neo4jGraph(
            url=neo4j_uri,
            username=neo4j_user,
            password=neo4j_password
        )
        return graph
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Could not connect to Neo4j: {str(e)}")

class ChatRequest(BaseModel):
    query: str

class IngestRequest(BaseModel):
    text: str
    source: str = "unknown"

@app.get("/health")
async def health_check():
    try:
        graph = get_graph()
        # Simple query to verify connection
        result = graph.query("RETURN 1 AS number")
        return {"status": "healthy", "neo4j_connection": "successful", "test_query": result}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

@app.post("/ingest")
async def ingest(request: IngestRequest):
    graph = get_graph()
    
    # Simple chunking logic (split by double newlines to get paragraphs)
    paragraphs = [p.strip() for p in request.text.split("\n\n") if p.strip()]
    
    if not paragraphs:
        raise HTTPException(status_code=400, detail="No valid text provided")

    # Parameterized Cypher query to create Document and Chunk nodes
    query = """
    MERGE (d:Document {id: $source})
    WITH d
    UNWIND $chunks AS chunk
    CREATE (c:Chunk {text: chunk.text, chunk_id: chunk.id})
    CREATE (d)-[:HAS_CHUNK]->(c)
    """
    
    chunks_data = [{"text": p, "id": f"{request.source}_chunk_{i}"} for i, p in enumerate(paragraphs)]
    
    try:
        graph.query(query, params={"source": request.source, "chunks": chunks_data})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
        
    return {
        "message": "Ingestion successful",
        "source": request.source,
        "chunks_processed": len(paragraphs)
    }

@app.post("/chat")
async def chat(request: ChatRequest):
    # Placeholder for GraphCypherQAChain integration
    # In a full implementation, you would use LangChain here to convert the query to Cypher
    # and return the synthesized answer.
    
    graph = get_graph()
    schema = graph.schema
    
    return {
        "message": "GraphRAG endpoint placeholder.",
        "received_query": request.query,
        "graph_schema": schema
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)