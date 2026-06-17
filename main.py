import pandas as pd

from langchain_community.document_loaders import PyPDFLoader
from langchain_qdrant import QdrantVectorStore

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

from questions import QUESTIONS

from evaluation.latency import measure_latency
from evaluation.accuracy import calculate_accuracy
from evaluation.recall import calculate_recall

import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import Font
from openpyxl.worksheet.table import (
    Table,
    TableStyleInfo
)

# ==========================
# CHUNKERS
# ==========================

from chunkers.fixed import chunk_documents as fixed_chunker
from chunkers.recursive import chunk_documents as recursive_chunker
from chunkers.semantic import chunk_documents as semantic_chunker
from chunkers.sentence_based import chunk_documents as sentence_chunker
from chunkers.paragraph_based import chunk_documents as paragraph_chunker
from chunkers.document_structure import chunk_documents as structure_chunker

# ==========================
# EMBEDDINGS
# ==========================

from embeddings.bge_small import get_embedding as bge_small
# from embeddings.bge_large import get_embedding as bge_large
from embeddings.e5_small import get_embedding as e5_small
from embeddings.sentence_transformers import get_embedding as sentence_transformer
# from embeddings.instructor_xl import get_embedding as instructor_xl

# ==========================
# CONFIG
# ==========================

PDF_PATH = "data/Msc.pdf"

chunkers = {
    "Fixed": fixed_chunker,
    "Recursive": recursive_chunker,
    "Semantic": semantic_chunker,
    "Sentence": sentence_chunker,
    "Paragraph": paragraph_chunker,
    "Structure": structure_chunker
}

embeddings = {
    "BGE Small": bge_small,
    # "BGE Large": bge_large,
    "E5 Small": e5_small,
    "Sentence Transformer": sentence_transformer,
    # "Instructor XL": instructor_xl
}

# ==========================
# LOAD PDF
# ==========================

loader = PyPDFLoader(PDF_PATH)
docs = loader.load()

print(f"\nPDF Pages: {len(docs)}")

# ==========================
# QDRANT
# ==========================

client = QdrantClient(
    host="localhost",
    port=6333
)

experiment_results = []

# ==========================
# LOOP
# ==========================

for chunker_name, chunker_func in chunkers.items():

    print(f"\nRunning Chunker: {chunker_name}")

    chunks = chunker_func(docs)

    print(f"Chunks: {len(chunks)}")

    for embedding_name, embedding_func in embeddings.items():

        print(
            f"Running Embedding: {embedding_name}"
        )

        embedding_model = embedding_func()

        vector_size = len(
            embedding_model.embed_query("test")
        )

        collection_name = (
            f"{chunker_name}_{embedding_name}"
            .lower()
            .replace(" ", "_")
        )

        collections = [
            c.name
            for c in client.get_collections().collections
        ]

        if collection_name in collections:
            client.delete_collection(
                collection_name=collection_name
            )

        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE
            )
        )

        vector_db = QdrantVectorStore(
            client=client,
            collection_name=collection_name,
            embedding=embedding_model
        )

        vector_db.add_documents(chunks)

        retriever = vector_db.as_retriever()

        accuracy_hits = []
        recall_hits = []
        latencies = []

        for item in QUESTIONS:

            question = item["question"]
            keyword = item["keyword"]

            latency = measure_latency(
                retriever,
                question
            )

            latencies.append(latency)

            results = vector_db.similarity_search(
                query=question,
                k=3
            )

            found = False

            for doc in results:

                if keyword.lower() in doc.page_content.lower():
                    found = True
                    break

            accuracy_hits.append(found)
            recall_hits.append(found)

        accuracy = calculate_accuracy(
            accuracy_hits
        )

        recall = calculate_recall(
            recall_hits
        )

        avg_latency = round(
            sum(latencies) / len(latencies),
            2
        )

        experiment_results.append({
            "chunking": chunker_name,
            "embedding": embedding_name,
            "chunks": len(chunks),
            "accuracy": accuracy,
            "recall@3": recall,
            "avg_latency_ms": avg_latency
        })

        print(
            f"Accuracy={accuracy}% "
            f"Recall={recall}% "
            f"Latency={avg_latency}ms"
        )


# ==========================
# SAVE CSV + EXCEL
# ==========================



# Create DataFrame

df = pd.DataFrame(
    experiment_results
)

# Sort Results

df = df.sort_values(
    by=[
        "accuracy",
        "recall@3",
        "avg_latency_ms"
    ],
    ascending=[
        False,
        False,
        True
    ]
)

# Add Ranking

df.insert(
    0,
    "rank",
    range(
        1,
        len(df) + 1
    )
)

# ==========================
# SAVE CSV
# ==========================

df.to_csv(
    "benchmark_results.csv",
    index=False
)

# ==========================
# SAVE EXCEL
# ==========================

excel_file = "benchmark_results.xlsx"

with pd.ExcelWriter(
    excel_file,
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Results",
        index=False
    )

# ==========================
# FORMAT EXCEL
# ==========================

wb = load_workbook(
    excel_file
)

ws = wb["Results"]

# Bold Headers

for cell in ws[1]:

    cell.font = Font(
        bold=True
    )

# Create Excel Table

last_row = ws.max_row
last_col = ws.max_column

table_ref = (
    f"A1:"
    f"{chr(64 + last_col)}"
    f"{last_row}"
)

table = Table(
    displayName="RAGBenchmark",
    ref=table_ref
)

style = TableStyleInfo(
    name="TableStyleMedium9",
    showRowStripes=True,
    showColumnStripes=False
)

table.tableStyleInfo = style

ws.add_table(table)

# Auto Column Width

for column in ws.columns:

    max_length = 0

    column_letter = (
        column[0].column_letter
    )

    for cell in column:

        try:

            if cell.value:

                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        except:
            pass

    ws.column_dimensions[
        column_letter
    ].width = max_length + 5

# Freeze Header

ws.freeze_panes = "A2"

wb.save(
    excel_file
)

# ==========================
# TERMINAL OUTPUT
# ==========================

print("\n")
print("=" * 120)

print(df)

print("=" * 120)

print(
    "\nCSV Saved  -> benchmark_results.csv"
)

print(
    "Excel Saved -> benchmark_results.xlsx"
)

print(
    f"\nTop Experiment:"
)

print(
    df.iloc[0]
)