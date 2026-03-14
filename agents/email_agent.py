from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os


llm = ChatGroq(
    temperature=0.1,
    model="llama-3.3-70b-versatile",
    groq_api_key=os.getenv("GROQ_API_KEY")
)


def email_agent(state):
    user_input = state["input"]

    prompt = ChatPromptTemplate.from_template("""
You are a professional executive assistant.

Write a clear, well-structured, professional email for the following request:

{input}

Make it:
- Polite
- Clear
- Concise
- Properly formatted with subject line
""")

    chain = prompt | llm
    response = chain.invoke({"input": user_input})

    return {
        **state,
        "output": response.content
    }