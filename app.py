
# from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

## call environment variables
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")

## Langsmith tracking
os.environ["LANGCHAIN_TRACING_V2"] = "true"

## Creating chatbot
prompt = ChatPromptTemplate(
    [
        ("system", "You are a helpful assitant. Please provide response to the user queries."),
        ("user", "Question:{question}")
    ]
)

## streamlit framework
st.title("Langchain Demo with llama3")
input_text = st.text_input("Search the topic you want")

## Open AI LLM call
try:
    # llm = ChatOpenAI(model="gpt-3.5-turbo")
    llm = ChatOllama(model="llama3")
except Exception as e:
    st.error("Wait! The API Key is still missing. Check your .env file name.")

output_parser= StrOutputParser()

## Chain
chain= prompt|llm|output_parser

if input_text:
    try:
        response = chain.invoke({'question': input_text})
        st.write(response)
    except Exception as e:
        st.error(f"An error occurred: {e}")
