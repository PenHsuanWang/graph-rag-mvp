# Neo4j Fundamental Training Tutorial Design
**Target Audience**: Beginners with little or no prior experience in graph databases. They may have a background in relational databases (SQL) or document stores (NoSQL).
**Objective**: To introduce the core concepts of graph databases, how they differ from traditional RDBMS, and to teach the basics of using Neo4j and the Cypher query language.

---

## Module 1: Introduction to Graph Databases
**Goal**: Understand the "Why" behind graph databases.
1. **What is a Graph Database?**
   - Definition of a graph (Nodes, Relationships/Edges).
   - The Labeled Property Graph (LPG) model (Labels, Properties).
2. **Relational vs. Graph**
   - The problem with JOINs in RDBMS (performance degradation with deep joins).
   - "Index-free adjacency" in Graph DBs (relationships are pointers, traversing them is $O(1)$).
3. **Use Cases**
   - Fraud detection, Recommendation engines, Identity and Access Management (IAM), Network/IT Operations, and Knowledge Graphs (GraphRAG).

## Module 2: Getting Started with Neo4j
**Goal**: Familiarize users with the Neo4j environment and tools.
1. **The Neo4j Ecosystem**
   - Neo4j Desktop / Neo4j Aura (Cloud) / Docker setup.
2. **The Neo4j Browser**
   - Overview of the UI.
   - Running the first built-in command (`:play intro`).
   - Viewing the schema and database metadata.

## Module 3: Introduction to Cypher (The Query Language)
**Goal**: Learn the ASCII-art inspired syntax to read and write graph data.
1. **The Anatomy of Cypher**
   - `()` representing Nodes.
   - `[]` representing Relationships.
   - `->` representing Direction.
   - Example: `(Person)-[ACTED_IN]->(Movie)`
2. **Creating Data (CREATE & MERGE)**
   - Creating simple nodes: `CREATE (p:Person {name: 'Tom Hanks'})`
   - Creating relationships between nodes.
   - The power of `MERGE` (Upsert: Match if exists, Create if it doesn't).
3. **Reading Data (MATCH & RETURN)**
   - Basic matching: `MATCH (p:Person) RETURN p LIMIT 10`
   - Filtering with `WHERE` clauses.
   - Returning specific properties vs. returning the whole node.

## Module 4: Intermediate Cypher & Graph Traversals
**Goal**: Perform complex, multi-hop queries to uncover hidden insights.
1. **Traversing Relationships**
   - Finding a specific pattern: "Who acted in movies directed by Steven Spielberg?"
   - Variable length paths: `MATCH (p:Person)-[:ACTED_IN*1..3]->(m:Movie)` (e.g., Six Degrees of Kevin Bacon).
2. **Aggregation & Ordering**
   - `COUNT()`, `COLLECT()`.
   - `ORDER BY`, `LIMIT`, `SKIP`.
3. **Updating and Deleting Data**
   - `SET` (adding/updating properties and labels).
   - `REMOVE` (deleting properties and labels).
   - `DELETE` vs `DETACH DELETE` (safely deleting nodes and their relationships).

## Module 5: Data Modeling for Graphs
**Goal**: Learn how to translate business requirements into a graph model.
1. **Whiteboarding the Model**
   - Nouns become Nodes, Verbs become Relationships.
2. **Graph Modeling Rules of Thumb**
   - When to use a Property vs. a Node (e.g., `Email` as a property of `User` vs. an `Email` node).
   - Avoid creating too many generic nodes; be specific with labels.
   - Relationships should be specific and directed.

## Module 6: Practical Lab – Building a Knowledge Graph (GraphRAG Context)
**Goal**: Apply what was learned by building a mini knowledge graph.
1. **Scenario**: Ingesting a set of documents and linking their concepts.
2. **Exercise**:
   - Create `Document` nodes.
   - Create `Chunk` or `Paragraph` nodes.
   - Create `Concept` or `Entity` nodes (e.g., "Neo4j", "Graph").
   - Link them: `(Document)-[:HAS_CHUNK]->(Chunk)-[:MENTIONS]->(Concept)`.
3. **Query Challenge**: 
   - Write a query to find all documents that mention a specific concept.

---

## Required Resources
- A local Neo4j instance (like the one running in Docker from our `docker-compose.yml`).
- A small, pre-made dataset (like the famous "Movies" dataset built into Neo4j) for Modules 3 and 4.
- Handouts/Cheat sheets for Cypher syntax.