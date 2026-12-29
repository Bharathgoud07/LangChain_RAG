
from langchain_text_splitters import RecursiveCharacterTextSplitter

from document_loader import load_documents


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=40
    )

    chunks = splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":

    documents = load_documents()

    chunks = split_documents(documents)

    print("Total chunks created:", len(chunks))

    for i, chunk in enumerate(chunks):

        print(f"\nChunk {i + 1}:")
        print("Content:", chunk.page_content)
        print("Metadata:", chunk.metadata)
