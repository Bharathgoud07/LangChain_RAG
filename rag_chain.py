from langchain_core.runnables import (
    RunnableLambda,
    RunnablePassthrough
)

from retriever import get_retriever
from prompt_template import prompt_template
from model import llm


def build_rag_chain():

    retriever = get_retriever()

    def retrieve_context(question):

        documents = retriever.invoke(question)

        context = "\n\n".join(
            document.page_content for document in documents
        )

        return context

    rag_chain = (
        {
            "context": RunnableLambda(retrieve_context),
            "question": RunnablePassthrough()
        }
        | prompt_template
        | llm
    )

    return rag_chain


if __name__ == "__main__":

    rag_chain = build_rag_chain()

    question = input("Ask your question: ")

    response = rag_chain.invoke(question)

    print("\nAnswer:")

for block in response.content:
    if block["type"] == "text":
        print(block["text"])