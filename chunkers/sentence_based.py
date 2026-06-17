from langchain_core.documents import Document
import nltk

nltk.download("punkt")

def chunk_documents(docs):

    chunks = []

    for doc in docs:

        sentences = nltk.sent_tokenize(
            doc.page_content
        )

        for sentence in sentences:

            chunks.append(
                Document(
                    page_content=sentence,
                    metadata=doc.metadata
                )
            )

    return chunks