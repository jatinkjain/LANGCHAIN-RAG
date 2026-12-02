from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from src.loader import load_and_split_doc
from src.vectorstore import create_vector_store
from src.rag_chain import create_rag_chain

load_dotenv()

# Build the RAG chain once when the server starts
chunks = load_and_split_doc("data/rag_chatbot_practice_notes.pdf")
retriever = create_vector_store(chunks)
rag_chain = create_rag_chain(retriever)

# Chat history for each user (kept in memory)
chat_histories = {}

app = FastAPI(title="RAG Chatbot API")


class Question(BaseModel):
    question: str
    session_id: str = "default"


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(data: Question):
    chat_history = chat_histories.setdefault(data.session_id, [])

    try:
        result = rag_chain.invoke({
            "question": data.question,
            "chat_history": chat_history,
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    chat_history.append(("user", data.question))
    chat_history.append(("assistant", result.content))

    return {"answer": result.content}
