import streamlit as st
import tempfile
import os

from core.document_processor import process_pdf
from core.vector_store import create_or_load_vectorstore
from core.chain import build_rag_chain


# -----------------------------
# Streamlit Page Config
# -----------------------------
st.set_page_config(
    page_title="Research Paper AI Assistant",
    layout="wide"
)

st.title("📚 Research Paper Management & Q&A System")
st.write("Upload a research paper PDF and ask questions about it.")


# -----------------------------
# Initialize Session State
# -----------------------------
if "qa_chain" not in st.session_state:
    st.session_state.qa_chain = None

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "pdf_processed" not in st.session_state:
    st.session_state.pdf_processed = False


# -----------------------------
# PDF Upload Section
# -----------------------------
st.header("📄 Upload Research Paper")

uploaded_file = st.file_uploader(
    "Upload a PDF file",
    type=["pdf"]
)

if uploaded_file is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        pdf_path = tmp_file.name

    st.success("✅ PDF uploaded successfully")

    with st.spinner("Processing PDF and building vector index..."):
        documents = process_pdf(pdf_path)
        vectorstore = create_or_load_vectorstore(documents)
        qa_chain = build_rag_chain(vectorstore)

        # Store in session state
        st.session_state.vectorstore = vectorstore
        st.session_state.qa_chain = qa_chain
        st.session_state.pdf_processed = True

    st.success("✅ Document indexed and ready for Q&A")


# -----------------------------
# Question Answering Section
# -----------------------------
st.header("💬 Ask Questions")

if not st.session_state.pdf_processed:
    st.info("Please upload a PDF to start asking questions.")
else:
    query = st.text_input("Ask a question about the uploaded paper:")

    if query:
        with st.spinner("Generating answer..."):
            response = st.session_state.qa_chain.invoke(query)

        st.subheader("📌 Answer")
        st.write(response)

        # Optional: show retrieved sources
        st.subheader("📚 Retrieved Context (Sources)")
        docs = st.session_state.vectorstore.similarity_search(query, k=4)

        for i, doc in enumerate(docs, start=1):
            st.markdown(f"**Source {i}:** Page {doc.metadata.get('page', 'N/A')}")
            st.write(doc.page_content[:500] + "...")
            st.markdown("---")


# -----------------------------
# Paper Summary Section
# -----------------------------
st.header("📝 Generate Paper Summary")

if st.session_state.pdf_processed:
    if st.button("Generate Summary"):
        summary_prompt = (
            "Provide a concise academic summary of this research paper "
            "in 5 bullet points covering problem, approach, contributions, "
            "results, and limitations."
        )

        with st.spinner("Generating summary..."):
            summary = st.session_state.qa_chain.invoke(summary_prompt)

        st.subheader("📄 Paper Summary")
        st.write(summary)
