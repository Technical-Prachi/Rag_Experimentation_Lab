from langchain_huggingface import HuggingFaceEmbeddings

def get_embedding():

    return HuggingFaceEmbeddings(
        model_name="intfloat/e5-small-v2"
    )