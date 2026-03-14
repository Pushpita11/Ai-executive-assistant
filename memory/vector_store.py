from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Free embedding model
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def get_vector_store():
    return Chroma(
        collection_name="assistant_memory",
        embedding_function=embedding,
        persist_directory="./chroma_db"
    )