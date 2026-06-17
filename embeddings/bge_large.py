from langchain_huggingface import HuggingFaceEmbeddings

def get_embedding():

    return HuggingFaceEmbeddings(
        model_name="BAAI/bge-large-en-v1.5"
    )