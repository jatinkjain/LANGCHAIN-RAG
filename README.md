# Conversational RAG Chatbot


A conversational RAG (Retrieval-Augmented Generation) chatbot built with **LangChain**, **ChromaDB**, **Groq** and **FastAPI**. It answers questions from a PDF document and understands follow-up questions.

**Live demo:** http://54.66.196.68:8000
(hosted on AWS EC2)


## Features

* PDF loading and chunking
* Local embeddings (Sentence Transformers)
* ChromaDB vector store and semantic retrieval
* Question rewriting for follow-up questions
* Handles small talk (hello, thanks) without saying "I don't know"
* FastAPI backend with a simple chat page
* Docker support and GitHub Actions CI
* Deployed on AWS EC2


## RAG Pipeline

```text
PDF -> Loader -> Text Splitter -> Embeddings -> ChromaDB
                                                   |
Question -> Question Rewriter -> Retriever <-------+
                                     |
                              RAG Prompt -> Groq LLM -> Answer
```


## Tech Stack

* Python, LangChain
* Groq (LLM)
* ChromaDB, Sentence Transformers (`all-MiniLM-L6-v2`)
* FastAPI, Uvicorn
* Docker, GitHub Actions
* AWS EC2


## Project Structure

```text
LANGCHAIN-RAG/
├── .github/workflows/ci.yml
├── data/
│   └── rag_chatbot_practice_notes.pdf
├── src/
│   ├── loader.py
│   ├── vectorstore.py
│   ├── LLM.py
│   ├── prompts.py
│   └── rag_chain.py
├── static/
│   └── index.html
├── app.py            # FastAPI app
├── main.py           # terminal version
├── Dockerfile
├── requirements.txt
└── README.md
```


## Run Locally

1. Clone the repo and install packages:

```bash
git clone https://github.com/jatinkjain/LANGCHAIN-RAG.git
cd LANGCHAIN-RAG
pip install -r requirements.txt
```

2. Create a `.env` file:

```text
GROQ_API_KEY=your_key_here
```

3. Start the server:

```bash
uvicorn app:app --reload
```

4. Open http://54.66.196.68:8000

To use the terminal version instead, run `python main.py`.


## Run with Docker

```bash
docker build -t rag-api .
docker run -p 8000:8000 -e GROQ_API_KEY=your_key_here rag-api
```


## Deployment

* The app runs in a Docker container on an **AWS EC2** instance.
* GitHub Actions checks the code and builds the Docker image on every push.


## Author

**Jatin Kumar Jain**
