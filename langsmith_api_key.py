from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


import streamlit as st
import os
os.environ["OPENAI_API_KEY"]="Enter api key"    
os.environ["LANGSMITH_TRACKING_V2"]="true"

os.environ["LANGSMITH_API_KEY"]="Enter api key"

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","I am chatbot. I am hear to assist you. Please type your query"),
        ("user","Question:{question}")
    ]
)

st.title('LLM-OPENAI PROJECT - CUSTOM GPT-5 BY PANCHU')
input_text=st.text_input("How may I help you")


llm=ChatOpenAI(model="gpt-5.4-mini", temperature=1)
output_parser= StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))

    
