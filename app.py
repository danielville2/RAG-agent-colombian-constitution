import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Colombian Constitution Chatbot", page_icon="🇨🇴")
st.title("🇨🇴 Colombian Constitution Chatbot")
st.markdown("Ask me anything about the Colombian Constitution!")

if not os.path.exists("vectorstore") or not os.listdir("vectorstore"):
    st.error("Vector store not found. Run `python ingest.py` first to process the PDF.")
    st.stop()

if "chain" not in st.session_state:
    from src.rag_chain import build_chain
    with st.spinner("Loading model..."):
        st.session_state.chain = build_chain()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about the Colombian Constitution..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.chain.invoke(prompt)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
