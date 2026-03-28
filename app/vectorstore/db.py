from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

CHROMA_PATH = "data/vectordb"

def create_vector_store(docs):
    texts = [d["content"] for d in docs]
    metadatas = [d["metadata"] for d in docs]

    db = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_model
    )

    db.add_texts(
        texts=texts,
        metadatas=metadatas
    )

    return db


def load_db():
    return Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_model
    )