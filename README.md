# Basic RAG Pipeline Using LangChain and Gemini

A beginner-friendly Retrieval-Augmented Generation (RAG) project built using Python, LangChain, Google Gemini, and ChromaDB.

## Project Overview

This project implements a basic RAG pipeline that allows users to ask questions about a custom knowledge base.

Instead of relying only on the LLM's pretrained knowledge, the system retrieves relevant information from stored documents and uses that context to generate answers.

## Architecture

1. Document Loading
2. Text Splitting
3. Embedding Generation
4. Vector Storage using ChromaDB
5. Semantic Retrieval
6. Prompt Construction
7. Answer Generation using Gemini

## Tech Stack

- Python
- LangChain
- Google Gemini API
- Gemini Embedding Model (`gemini-embedding-001`)
- ChromaDB
- python-dotenv

## Project Structure

```text
LangChain_RAG/
│
├── knowledge_base/
│   ├── django.txt
│   ├── python.txt
│   └── sql.txt
│
├── model.py
├── document_loader.py
├── text_splitter.py
├── embedding_generator.py
├── vector_store.py
├── retriever.py
├── prompt_template.py
├── rag_chain.py
│
├── .env.example
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/LangChain_RAG.git
cd LangChain_RAG
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install langchain langchain-core langchain-community langchain-google-genai langchain-chroma langchain-text-splitters chromadb python-dotenv
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Never commit your actual API key.

### 5. Build the vector database

```bash
python vector_store.py
```

### 6. Run the RAG application

```bash
python rag_chain.py
```

Enter a question when prompted.

## Example Questions

- What is Python?
- What are Django's features?
- What is SQL used for?
- What is machine learning?

The system retrieves relevant document chunks and generates an answer using Gemini. If the retrieved context does not contain sufficient information, the prompt instructs Gemini to say so.

## Key Learning Outcomes

- Understanding the RAG architecture.
- Loading and splitting documents.
- Generating embeddings.
- Storing and retrieving vectors.
- Building retrieval pipelines with LangChain.
- Connecting an LLM to retrieved context.
- Creating a basic RAG chain using LangChain Runnables.

## Future Improvements

- Hybrid Search
- Query Rewriting
- Reranking
- Contextual Compression
- Advanced RAG Evaluation

## Author

Bharath Goud

GitHub: https://github.com/Bharathgoud07