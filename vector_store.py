from langchain_chroma import Chroma

from model import embeddings
from document_loader import load_documents
from text_splitter import split_documents


def create_vector_store():

    documents = load_documents()

    chunks = split_documents(documents)

    ids = [
        f"{chunk.metadata['source']}_{i}"
        for i, chunk in enumerate(chunks)
    ]

    vector_store = Chroma(
        collection_name="knowledge_base",
        embedding_function=embeddings,
        persist_directory="./vector_store"
    )

    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    print("Total chunks stored:", vector_store._collection.count())

    return vector_store


if __name__ == "__main__":

    create_vector_store()