from langchain_groq import ChatGroq


def create_llm():
    
    chat_llm = ChatGroq(
        model="qwen/qwen3.8-27b",
        temperature=0.1,
        max_tokens=500 
    )

    return chat_llm