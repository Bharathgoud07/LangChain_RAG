
from model import embeddings
from document_loader import load_documents
from text_splitter import split_documents


def generate_embeddings(chunks):

    texts = [chunk.page_content for chunk in chunks]

    vectors = embeddings.embed_documents(texts)

    print("Total embeddings generated:", len(vectors))
    print("Embedding dimensions:", len(vectors[0]))

    return vectors


if __name__ == "__main__":

    documents = load_documents()

    chunks = split_documents(documents)

    vectors = generate_embeddings(chunks)
