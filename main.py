from dotenv import load_dotenv
from src.loader import load_and_split_doc
from src.vectorstore import create_vector_store
from src.rag_chain import create_rag_chain


load_dotenv()

chat_history = []

chunks = load_and_split_doc("data/rag_chatbot_practice_notes.pdf")

retriver = create_vector_store(chunks)

rag_chain = create_rag_chain(retriver)


while True:
    question = input("YOU: ").strip()

    if not question:
        print("Please enter your question")
        continue

    if question.lower() == "exit":
        print("BOT: GOODBYE!")
        break

    result = rag_chain.invoke({
        "question":question,
        "chat_history":chat_history
    })

    print(f"BOT: {result.content}\n")

    chat_history.append(("user",question))
    chat_history.append(("assistant",result.content))


