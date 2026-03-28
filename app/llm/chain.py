from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
from app.config import HF_TOKEN

def get_llm():
    return ChatOpenAI(
        model="meta-llama/Llama-3.1-8B-Instruct:novita",
        api_key=HF_TOKEN,
        base_url="https://router.huggingface.co/v1"
    )

def get_chain():
    prompt = ChatPromptTemplate.from_template("""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {question}

    Include video titles if possible.
    """)

    llm = get_llm()

    return prompt | llm