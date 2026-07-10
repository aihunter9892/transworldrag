import tempfile

import streamlit as st

from ingest import ingest
from query import ask

st.set_page_config(page_title="TW RAG", page_icon="📄")

PURPLE_CSS = """
<style>
.stApp { background-color: #F5F0FF; }
h1, h2, h3 { color: #3D2B7A; }
.stButton>button {
    background-color: #A58FE8;
    color: #3D2B7A;
    border: none;
}
.stButton>button:hover { background-color: #C9B8F5; }
[data-testid="stChatMessage"] {
    background-color: #E0D4FB;
    border-radius: 8px;
}
</style>
"""
st.markdown(PURPLE_CSS, unsafe_allow_html=True)

st.title("TW RAG")
st.caption("Ask questions over your PDFs — Jina embeddings + Pinecone + Gemini")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Upload PDF")
    uploaded = st.file_uploader("Choose a PDF", type="pdf")
    if uploaded and st.button("Ingest"):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded.getbuffer())
            tmp_path = tmp.name
        with st.spinner("Chunking + embedding + upserting..."):
            ingest(tmp_path)
        st.success(f"Ingested {uploaded.name}")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask a question about your documents")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask(question)
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
