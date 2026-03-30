# Graph RAG MVP - Neo4j & LangChain Development Environment

This project contains the Docker Compose configuration for running a multi-container local development environment to build a GraphRAG system using Neo4j and LangChain.

## Architecture

*   **Neo4j (`neo4j` container):** Community Edition graph database with the APOC plugin enabled, configured for persistence and memory management. The container is built from `neo4j/Dockerfile`.
*   **LangChain API (`langchain` container):** A Python 3.11 FastAPI backend connected to Neo4j using LangChain. The code inside the `langchain/` folder is mounted via a volume for live-reloading during development.

## Prerequisites

*   [Docker Desktop](https://www.docker.com/products/docker-desktop/) or Docker daemon running.
*   (Optional) An OpenAI API key if you want to use the LangChain OpenAI integrations.

## Quick Start

1.  **Initialize Directories:**
    Run the following command in the project root to create the local directories required for database persistence:
    ```bash
    mkdir -p neo4j/data neo4j/logs neo4j/import neo4j/plugins
    ```

2.  **Start the Services:**
    You can choose to start the entire GraphRAG solution or just Neo4j for data preparation.

    **Option A: Start Complete Solution (Neo4j + LangChain)**
    ```bash
    # Optionally export your OpenAI API key before running
    # export OPENAI_API_KEY="sk-your-key-here"
    
    docker compose up --build -d
    ```

    **Option B: Start Only Neo4j (Data Preparation)**
    ```bash
    docker compose up --build -d neo4j
    ```

3.  **Access the Interfaces:**
    *   **Neo4j Browser:** [http://localhost:7474](http://localhost:7474) (Login: `neo4j` / `graph_dev_pwd`)
    *   **LangChain API Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs) (Only available in Option A)
    *   **API Health Check:** [http://localhost:8000/health](http://localhost:8000/health) (Tests the LangChain -> Neo4j connection)

## Development Workflow

The `langchain` folder is mapped directly into the `graphrag_langchain` container. Any changes you make to `langchain/main.py` or other files in that directory will automatically reload the FastAPI server.

To add new dependencies, update `langchain/requirements.txt` and rebuild the container:
```bash
docker compose up --build -d langchain
```

## Stopping the Instance

To stop the containers without deleting the persisted Neo4j data:

```bash
docker compose down
```
