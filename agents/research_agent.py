from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os

llm = ChatGroq(
    temperature=0.1,
    model="llama-3.3-70b-versatile",
    groq_api_key=os.getenv("GROQ_API_KEY")
)
def research_agent(state):
    user_input = state["input"]

    prompt = ChatPromptTemplate.from_template("""
Provide a structured, detailed research explanation for:

{input}
""")

    chain = prompt | llm
    response = chain.invoke({"input": user_input})

    return {"output": response.content}