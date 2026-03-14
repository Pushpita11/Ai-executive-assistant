from langchain_groq import ChatGroq
import os

llm = ChatGroq(
    temperature=0.1,
    model="llama-3.3-70b-versatile",
    groq_api_key=os.getenv("GROQ_API_KEY")
)

def writer_agent(state):
    user_input = state["input"]

    prompt = ChatPromptTemplate.from_template(
        """
        You are a professional executive email writer.
        Draft a clear and professional email for:

        {user_input}
        """
    )

    chain = prompt | llm
    response = chain.invoke({"user_input": user_input})

    return {"output": response.content}