from langchain_community.embeddings import HuggingFaceInstructEmbeddings

def get_embedding():
    return HuggingFaceInstructEmbeddings(
        model_name="hkunlp/instructor-xl"
    )