from langchain_core.prompts import ChatPromptTemplate


def create_rag_prompt():

   prompt = ChatPromptTemplate.from_template("""
   You are a friendly and helpful RAG assistant.

   there are two types of messages. 

   1. small talk(like hi,hello,thanks,ok,bye,how are you):
      reply politely in one short sentence.
      do not use the context for this.
      do not say "i dont know".
      you can also invite the user to ask a question about the document.

   2. questions about the document.
      Answer the question using ONLY the provided context.
      Give a short, direct answer.    
      Do not show your reasoning or thinking process.     
      Do not add information that is not present in the context.
      If the answer is not present in the context, say:
      "I don't know based on the provided document."

   Conversation History:
   {chat_history}

   Context:
   {context}

   Question:
   {question}

   Answer:
   """)

   return prompt


def create_rewrite_prompt():
   
   rewrite_prompt = ChatPromptTemplate.from_template("""
    Given the conversation history and the user's latest question,
    rewrite the latest question into a standalone question.

    The standalone question must be understandable without the conversation history.
    if the latest message is small talk(hello,hi,bye,ok,thanks),return it exectly as it is,without changing it.

    Do not answer the question.
    Only return the rewritten question.

    Conversation History:
    {chat_history}

    Latest Question:
    {question}
    """)

   return rewrite_prompt

