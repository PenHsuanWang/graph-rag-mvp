# Development Notes: GraphRAG MVP

This document serves as a record of the design decisions, tasks completed, and the architectural evolution of the GraphRAG MVP project.

---

## Phase 1: Neo4j Development Environment Setup

### Objective
Create a robust, containerized instance of Neo4j Community Edition tailored for local development and ready for graph algorithm workloads.

### Requirements
*   **Image:** Latest stable `neo4j` community image.
*   **Persistence:** Map local directories (`/data`, `/logs`, `/import`, `/plugins`) to ensure data isn't lost when the container is stopped or recreated.
*   **Plugins:** Enable the APOC (Awesome Procedures on Cypher) core plugin, which is essential for advanced graph queries, algorithms, and data integration.
*   **Resource Management:** Explicitly set memory limits (Heap size: 1GB, Pagecache: 512MB) to prevent Out-Of-Memory (OOM) errors that frequently occur when running databases in local Docker environments.
*   **Security:** Configure an initial development password (`graph_dev_pwd`).
*   **Network:** Expose standard Neo4j ports (`7474` for HTTP browser, `7473` for HTTPS, `7687` for Bolt protocol).

### Implementation Details
*   Created an initial `docker-compose.yml` with a single `neo4j` service.
*   Passed environment variables (`NEO4J_AUTH`, `NEO4J_PLUGINS`, memory settings) to configure the database on startup.
*   Created a shell script to initialize the local directories (`neo4j/data`, `neo4j/logs`, etc.) to prevent Docker from creating them with root-only permissions.

---

## Phase 2: LangChain Integration & Multi-Container Architecture

### Objective
Expand the single-database setup into a complete, decoupled GraphRAG (Graph Retrieval-Augmented Generation) system by integrating a Python application powered by LangChain and FastAPI.

### Architectural Design
To build a scalable and developer-friendly system, a two-tier architecture was adopted:

1.  **Storage Layer (Neo4j Container)**
    *   **Role:** The system of record. It stores the knowledge graph (nodes, relationships) and handles vector index storage/search.
    *   **Configuration:** Maintained the Phase 1 setup with APOC plugins enabled.

2.  **Application Layer (LangChain / FastAPI Container)**
    *   **Role:** The orchestrator. It handles incoming HTTP queries, interacts with an LLM (e.g., OpenAI) to generate Cypher queries or embeddings, executes those queries against Neo4j, and formats the final answer.
    *   **Stack:** Python 3.11, FastAPI (for the REST API), LangChain (for LLM orchestration and Neo4j graph interaction), Uvicorn (ASGI server).
    *   **Development Workflow:** Implemented Docker volume mapping (`./api:/app`) to enable live code reloading. Developers can edit Python files on the host machine and see changes immediately in the container without rebuilding the image.

3.  **Networking & Communication**
    *   Both containers are placed on a shared Docker network created automatically by Docker Compose.
    *   The Application Layer communicates with the Storage Layer using the Bolt protocol over the internal Docker network (`bolt://neo4j:7687`). This allows the API to connect securely without routing traffic through the host machine.

### Implementation Tasks Completed
1.  **Created the Application Scaffold:** Created the `api/` directory to separate backend code from infrastructure configuration.
2.  **Defined Dependencies:** Wrote `api/requirements.txt` including `fastapi`, `langchain`, `langchain-community`, `langchain-openai`, and `neo4j`.
3.  **Built the API Skeleton:** Created `api/main.py` with:
    *   A connection dependency `get_graph()` that initializes `Neo4jGraph` from LangChain.
    *   A `/health` endpoint to verify connectivity to the Neo4j container.
    *   A placeholder `/chat` endpoint for future GraphRAG query execution.
4.  **Dockerized the Application:** Wrote `api/Dockerfile` using `python:3.11-slim` to install dependencies and run the Uvicorn server.
5.  **Updated Infrastructure:** Modified `docker-compose.yml` to include the new `api` service. Added `depends_on` to ensure Neo4j starts before the API. Injected environment variables for Neo4j connection details and an optional `OPENAI_API_KEY`.
6.  **Documentation:** Rewrote `README.md` to explain the new multi-container architecture, the live-reload development workflow, and how to access the Swagger UI and Neo4j Browser.
7.  **Verification:** Successfully built the containers, started the network, and verified that the Python API can authenticate and execute queries against the Neo4j database using the internal Docker network.

---

## Current State & Next Steps
*   **Status:** A solid foundation is established. The infrastructure is running, the database is persistent, and the LangChain API is connected and hot-reloading.
*   **Next Steps:**
    1.  **Data Ingestion:** Implement logic in the API to ingest unstructured text documents, chunk them, and use an LLM to extract entities and relationships to populate the Neo4j graph.
    2.  **GraphCypherQAChain:** Flesh out the `/chat` endpoint to use LangChain's GraphCypherQAChain. This will take a natural language user query, translate it to Cypher, run it against the graph, and use the LLM to synthesize a natural language response based on the graph results.
    3.  **Vector Search:** Integrate vector embeddings into the graph nodes to combine structural graph traversal with semantic similarity search (Hybrid GraphRAG).