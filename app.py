import streamlit as st
from groq import Groq

st.title("作業用 AI Chatbot 🤖")

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("請輸入問題")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=st.session_state.messages
    )

    reply = response.choices[0].message.content
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])
