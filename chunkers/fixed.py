from langchain_text_splitters import CharacterTextSplitter

def chunk_documents(docs):
    splitter = CharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    return splitter.split_documents(docs)