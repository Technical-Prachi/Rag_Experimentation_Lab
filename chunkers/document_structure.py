import re
from langchain_core.documents import Document

def chunk_documents(docs):

    chunks = []

    pattern = r"\n(?=[A-Z][A-Z\s]{3,})"

    for doc in docs:

        sections = re.split(
            pattern,
            doc.page_content
        )

        for section in sections:

            if section.strip():

                chunks.append(
                    Document(
                        page_content=section,
                        metadata=doc.metadata
                    )
                )

    return chunks