# Conversational RAG Chatbot with LangChain

A conversational RAG (Retrieval-Augmented Generation) chatbot built with **LangChain**, **Hugging Face**, **ChromaDB**, and **local Hugging Face embeddings**.

The chatbot loads information from a PDF, splits it into chunks, converts the chunks into embeddings, stores them in ChromaDB, retrieves relevant information for each question, and generates an answer using a Hugging Face LLM.


## Features

*  PDF document loading
*  Document chunking
*  Local Hugging Face embeddings
*  ChromaDB vector store
*  Semantic retrieval
*  Question rewriting for follow-up questions
*  Hugging Face LLM


## RAG Pipeline

```text
PDF
 ↓
Document Loader
 ↓
Text Splitter
 ↓
Chunks
 ↓
Hugging Face Embeddings
 ↓
ChromaDB
 ↓
Retriever
 ↓
Question Rewriter
 ↓
Relevant Context
 ↓
RAG Prompt
 ↓
Hugging Face LLM
 ↓
Answer
```


## Project Structure

```text
rag langchain/
│
├── data/
│   └── rag_chatbot_practice_notes.pdf
│
├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── vectorstore.py
│   ├── llm.py
│   ├── prompts.py
│   └── rag_chain.py
│
├── .env
├── .gitignore
├── main.py
└── README.md
```


## Technologies Used

* Python
* LangChain
* Hugging Face
* ChromaDB
* Sentence Transformers
* PyPDF
* python-dotenv


## Models

### LLM

```text
openai/gpt-oss-120b
```

The model is accessed through Hugging Face.

### Embedding Model

```text
sentence-transformers/all-MiniLM-L6-v2
```

The embedding model runs locally.



## Author

**Jatin Kumar**
