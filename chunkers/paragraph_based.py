from langchain_core.documents import Document

def chunk_documents(docs):

    chunks = []

    for doc in docs:

        paragraphs = [
            p.strip()
            for p in doc.page_content.split("\n\n")
            if p.strip()
        ]

        for para in paragraphs:

            chunks.append(
                Document(
                    page_content=para,
                    metadata=doc.metadata
                )
            )

    return chunks