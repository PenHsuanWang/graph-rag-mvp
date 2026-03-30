# Neo4j Knowledge Graph Walkthrough: Photolithography Domain

Welcome! This guide will walk you through how to use the Neo4j Graph Database to explore the Photolithography knowledge graph extracted from the textbook *"Principles of Lithography -- 3rd Edition"*. 

By the end of this guide, you will know how to visualize the network of chapters and concepts, and how to query specific textual knowledge from the database based on keywords.

---

## 1. Accessing the Neo4j Workspace

1. Open your favorite web browser.
2. Navigate to the Neo4j Browser UI: **[http://localhost:7474](http://localhost:7474)**
3. In the login screen, enter the database connection details:
   * **Connect URL:** `neo4j://localhost:7687` (or `bolt://localhost:7687`)
   * **Username:** `neo4j`
   * **Password:** `graph_dev_pwd`
4. Click **Connect**.

You are now in the Neo4j Query Console! You can type queries into the large text box at the top and press the **Play** button (or `Ctrl+Enter` / `Cmd+Enter`) to run them.

---

## 2. Understanding the Graph Schema

Before querying, it helps to understand how the data is structured. The knowledge graph is built using **Nodes** (circles) and **Relationships** (arrows connecting the circles).

### Nodes (Entities)
* **`Domain`**: Represents the overall field (e.g., "Photolithography").
* **`Book`**: Represents the textbook itself.
* **`Chapter`**: Represents the chapters within the book.
* **`TextChunk`**: Represents a specific paragraph or section of text extracted directly from the book. 
* **`Concept`**: Represents a keyword or multi-word term (e.g., "Optical Lithography", "Photoresist").

### Relationships
* `(Book) -[:BELONGS_TO]-> (Domain)`
* `(Chapter) -[:PART_OF]-> (Book)`
* `(TextChunk) -[:PART_OF]-> (Chapter)`
* `(TextChunk) -[:HAS_KEYWORD]-> (Concept)`

---

## 3. Visualizing the Node Network

Let's start by looking at the visual graph! Copy and paste the following queries into the top command bar and run them.

### A. View the Book and its Chapters
This query retrieves the Book and all the Chapters connected to it.
```cypher
MATCH (b:Book)-[r:PART_OF]-(ch:Chapter)
RETURN b, r, ch
```
* **Tip:** In the visualizer window below the query bar, you can click and drag nodes to arrange them. You can also click on the `Book` or `Chapter` labels at the top of the visualization frame to change their colors and sizes!

### B. View Concepts for a Specific Chapter
Let's see what keywords were extracted from "Chapter 3".
```cypher
MATCH (ch:Chapter {title: 'Chapter 3 Photoresists'})<-[:PART_OF]-(tc:TextChunk)-[:HAS_KEYWORD]->(c:Concept)
RETURN ch, tc, c LIMIT 50
```
* **Tip:** Double-clicking on a node in the visualizer will automatically expand it, showing you all other nodes connected to it.

---

## 4. How to Extract Text Content using Keywords

While visual graphs are great for understanding structure, sometimes you just want the data. Neo4j's query language (Cypher) allows you to extract the raw text content stored in the `TextChunk` nodes based on a specific `Concept` keyword.

### A. Read text related to a specific Concept
Suppose you want to know what the book says about **"Optical Lithography"**. Run this query:
```cypher
MATCH (c:Concept)<-[:HAS_KEYWORD]-(tc:TextChunk)-[:PART_OF]->(ch:Chapter)
WHERE c.name =~ '(?i).*Optical Lithography.*'
RETURN ch.title AS Chapter, tc.content AS ExtractedText
```
*(The `(?i)` part makes the search case-insensitive).*

Click the **Table** or **Text** icon on the left side of the results pane to read the `ExtractedText` easily. 

### B. Find all concepts mentioned in the Overview
If you want to see a list of all distinct topics covered in Chapter 1:
```cypher
MATCH (ch:Chapter {title: 'Chapter 1 Overview of Lithography'})<-[:PART_OF]-(:TextChunk)-[:HAS_KEYWORD]->(c:Concept)
RETURN DISTINCT c.name AS Topic
ORDER BY Topic ASC
```

### C. Search the raw text directly
If a specific word wasn't extracted as a Concept, but you still want to search the actual book text for a specific string (like "diffraction"):
```cypher
MATCH (tc:TextChunk)-[:PART_OF]->(ch:Chapter)
WHERE tc.content CONTAINS 'diffraction'
RETURN ch.title AS Chapter, tc.content AS TextContent
LIMIT 5
```

---

## 5. Pro Tips for the Neo4j UI
1. **Saving Queries:** If you write a query you like, click the "Star" icon next to the run button to save it to your favorites.
2. **Node Properties:** If you are looking at the graph visualization, simply **click once** on a `TextChunk` node. Look at the bottom or right side of the screen, and you will see the full `content` text property displayed.
3. **Clearing the Screen:** Type `:clear` in the query bar to clear your screen of past query results.

Happy Graphing!