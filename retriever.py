from langchain_chroma import Chroma

from model import embeddings


def get_retriever():

    vector_store = Chroma(
        collection_name="knowledge_base",
        embedding_function=embeddings,
        persist_directory="./vector_store"
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 5}
    )

    return retriever


if __name__ == "__main__":

    retriever = get_retriever()

    question = input("Ask your question: ")

    results = retriever.invoke(question)

    print("\nRetrieved Documents:")

    for i, document in enumerate(results):

        print(f"\nResult {i + 1}:")
        print("Content:", document.page_content)
        print("Metadata:", document.metadata)