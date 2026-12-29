from langchain_core.prompts import ChatPromptTemplate


prompt_template = ChatPromptTemplate.from_template(
    """
    Answer the question using only the following context.

    If the answer is not available in the context,
    say "I don't have enough information to answer."

    Context:
    {context}

    Question:
    {question}
    """
)


if __name__ == "__main__":

    prompt = prompt_template.invoke({
        "context": "Python is a high-level programming language.",
        "question": "What is Python?"
    })

    print(prompt)