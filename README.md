# RAG Experimentation Lab

## Overview

This project benchmarks different chunking strategies and embedding models used in Retrieval-Augmented Generation (RAG) systems.

The goal is to understand how chunking and embedding choices impact:

* Retrieval Accuracy
* Recall@K
* Latency
* Overall RAG Performance

Instead of building a single RAG pipeline, this project focuses on evaluating and comparing multiple configurations to identify the most effective setup.

---

# Motivation

During RAG development, retrieval quality depends heavily on:

1. How documents are chunked
2. Which embedding model is used
3. Vector search performance

Two systems using the same LLM can produce very different results because of retrieval design choices.

This project was created to systematically compare those design decisions.

---

# Project Structure

```text
Rag_experiment_lab/

├── chunkers/
│   ├── fixed.py
│   ├── recursive.py
│   ├── semantic.py
│   ├── sentence_based.py
│   ├── paragraph_based.py
│   └── document_structure.py
│
├── embeddings/
│   ├── bge_small.py
│   ├── e5_small.py
│   └── sentence_transformers.py
│
├── evaluation/
│   ├── accuracy.py
│   ├── recall.py
│   ├── latency.py
│   └── cost.py
│
├── data/
│   └── Msc.pdf
│
├── questions.py
├── main.py
├── benchmark_results.csv
├── benchmark_results.xlsx
└── README.md
```

---

# Technologies Used

* Python
* LangChain
* Qdrant
* Sentence Transformers
* HuggingFace Embeddings
* Pandas
* OpenPyXL
* Docker

---

# Chunking Strategies Evaluated

## 1. Fixed Size Chunking

Splits text into chunks of a predefined size.

### Advantages

* Fast
* Simple implementation
* Low computational cost

### Limitations

* Can break sentences
* Context loss possible

### Best Use Cases

* Prototypes
* Large datasets
* Cost-sensitive systems

---

## 2. Recursive Character Chunking

Recursively splits text using:

* Paragraphs
* Sentences
* Words

while preserving context whenever possible.

### Advantages

* Strong context preservation
* Industry standard for many RAG systems

### Limitations

* Slightly slower than fixed chunking

### Best Use Cases

* PDF Chatbots
* Knowledge Assistants
* General-purpose RAG

---

## 3. Semantic Chunking

Uses embeddings to split content based on semantic meaning rather than character count.

### Advantages

* Better contextual grouping
* High retrieval quality

### Limitations

* More computationally expensive
* Slower indexing

### Best Use Cases

* Research Papers
* Technical Documentation
* Legal Documents

---

## 4. Sentence-Based Chunking

Creates chunks from individual sentences.

### Advantages

* Preserves sentence boundaries
* High precision

### Limitations

* Generates many small chunks

### Best Use Cases

* FAQ Systems
* Educational Content
* QA Datasets

---

## 5. Paragraph-Based Chunking

Treats each paragraph as an independent chunk.

### Advantages

* Natural document structure
* Easy interpretation

### Limitations

* Variable chunk sizes

### Best Use Cases

* Blogs
* Reports
* Articles

---

## 6. Document Structure-Based Chunking

Uses document headings and sections to create chunks.

Example:

* Introduction
* Methodology
* Results
* Conclusion

### Advantages

* Maintains logical document structure
* Excellent context retention

### Limitations

* Depends on document formatting

### Best Use Cases

* Research Papers
* Technical Manuals
* Company Reports

---

# Embedding Models Evaluated

## 1. Sentence Transformers

Model:

all-MiniLM-L6-v2

### Advantages

* Lightweight
* Fast
* Low memory consumption

### Best Use Cases

* Small RAG Systems
* Beginner Projects

---

## 2. BGE Small

Model:

BAAI/bge-small-en-v1.5

### Advantages

* Strong retrieval quality
* Fast inference

### Best Use Cases

* Lightweight production systems

---

## 3. E5 Small

Model:

intfloat/e5-small-v2

### Advantages

* Optimized for retrieval
* Strong semantic search performance

### Best Use Cases

* Search Systems
* Knowledge Retrieval

---

# Evaluation Metrics

## Retrieval Accuracy

Measures how often relevant chunks are retrieved.

Formula:

Accuracy = Correct Retrievals / Total Queries

---

## Recall@K

Measures whether relevant chunks appear within the top K retrieved results.

Formula:

Recall@K = Retrieved Relevant Chunks / Total Relevant Chunks

---

## Latency

Measures retrieval speed.

Formula:

Latency = Retrieval End Time − Retrieval Start Time

---

## Cost

Used to estimate embedding generation expenses for paid embedding APIs.

Primarily relevant for:

* OpenAI Embeddings
* Gemini Embeddings

---

# Experimental Setup

### Chunking Methods

* Fixed
* Recursive
* Semantic
* Sentence-Based
* Paragraph-Based
* Document Structure-Based

### Embedding Models

* BGE Small
* E5 Small
* Sentence Transformers

### Vector Database

Qdrant

### Similarity Metric

Cosine Similarity

### Retrieval

Top-K = 3

---

# Benchmark Results

Results are automatically generated and exported as:

* benchmark_results.csv
* benchmark_results.xlsx

Metrics include:

* Chunk Count
* Accuracy
* Recall@3
* Average Latency

Results are ranked using:

1. Highest Accuracy
2. Highest Recall
3. Lowest Latency

---

# Key Findings

* Retrieval quality varies significantly across chunking strategies.
* Semantic chunking improves contextual grouping but increases complexity.
* Recursive chunking provides a strong balance between retrieval quality and latency.
* Sentence-based chunking generates a large number of chunks and may affect scalability.
* Embedding selection directly impacts retrieval effectiveness.

---

# How To Run

## Clone Repository

```bash
git clone <your-repository-url>
cd Rag_experiment_lab
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Start Qdrant

```bash
docker start <qdrant-container-name>
```

## Run Benchmark

```bash
python main.py
```

---

# Future Improvements

Planned additions:

* BGE Large
* Instructor XL
* OpenAI Embeddings
* Gemini Embeddings
* Precision@K
* MRR
* NDCG
* Hybrid Search
* Multi-Document Benchmarking
* LLM-as-a-Judge Evaluation

---

# Learning Outcome

This project helped move beyond simply building RAG applications and toward evaluating, comparing, and optimizing retrieval systems using measurable metrics.

The focus is on understanding why one RAG architecture performs better than another and making retrieval decisions based on evidence rather than assumptions.

---

## Author

Prachi Kushwaha

* IIT Madras BS Degree (Data Science and Applications)
* Interests: Generative AI, RAG Systems, Agentic AI, LLM Applications
