import streamlit as st
from openai import OpenAI

st.title("OpenAI Chatbot")

# API Key 저장
if "api_key" not in st.session_state:
    st.session_state.api_key = ""

api_key = st.text_input(
    "OpenAI API Key 입력",
    value=st.session_state.api_key,
    type="password"
)

st.session_state.api_key = api_key


@st.cache_data
def ask_llm(api_key, question):

    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=question
    )

    return response.output_text


question = st.text_input("질문 입력")

if st.button("질문하기"):

    if not api_key:
        st.error("API Key를 입력하세요.")
    elif not question:
        st.error("질문을 입력하세요.")
    else:
        answer = ask_llm(api_key, question)
        st.write(answer)
        