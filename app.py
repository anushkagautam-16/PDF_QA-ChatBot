import streamlit as st
import tempfile
import os

from pdf_utils import extract_text
from vectorstore import build_vectorstore
from qa_chain import build_qa_chain

st.set_page_config(page_title="PDF Q&A Chatbot", page_icon="📄")
st.title("📄 PDF Q&A Chatbot")
st.caption("Upload a PDF and ask questions about its content — powered by RAG")

if "qa_chain" not in st.session_state:
    st.session_state.qa_chain = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.sidebar:
    st.header("Upload PDF")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

    if uploaded_file:
        if st.button("Process PDF"):
            with st.spinner("Reading and indexing PDF..."):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(uploaded_file.read())
                    tmp_path = tmp.name

                text = extract_text(tmp_path)
                os.unlink(tmp_path)

                if not text.strip():
                    st.error("Could not extract text. Try a text-based PDF.")
                else:
                    vectorstore = build_vectorstore(text)
                    st.session_state.qa_chain = build_qa_chain(vectorstore)
                    st.session_state.chat_history = []
                    st.success("PDF indexed! Ask away.")

    if st.session_state.qa_chain:
        if st.button("Clear & Reset"):
            st.session_state.qa_chain = None
            st.session_state.chat_history = []
            st.rerun()

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if st.session_state.qa_chain:
    question = st.chat_input("Ask a question about your PDF...")
    if question:
        st.session_state.chat_history.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = st.session_state.qa_chain.invoke(question)
            st.write(answer)

        st.session_state.chat_history.append({"role": "assistant", "content": answer})
else:
    st.info("👈 Upload and process a PDF from the sidebar to start chatting.")