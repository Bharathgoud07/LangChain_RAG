
from pathlib import Path
from langchain_core.documents import Document


def load_documents():

    folder_path = Path("knowledge_base")

    documents = []

    for file_path in folder_path.glob("*.txt"):

        content = file_path.read_text(encoding="utf-8")

        document = Document(
            page_content=content,
            metadata={"source": file_path.name}
        )

        documents.append(document)

    return documents


if __name__ == "__main__":

    documents = load_documents()

    print("Total documents loaded:", len(documents))

    for document in documents:
        print("\nContent:", document.page_content)
        print("Metadata:", document.metadata)
