from langchain_community.vectorstores import FAISS
from core.embeddings import get_embeddings
import os

def create_or_load_vectorstore(documents=None):
    embeddings = get_embeddings()

    if os.path.exists("faiss_index"):
        # 🔐 Explicitly allow loading trusted local pickle
        return FAISS.load_local(
            "faiss_index",
            embeddings,
            allow_dangerous_deserialization=True
        )

    vectorstore = FAISS.from_documents(documents, embeddings)
    vectorstore.save_local("faiss_index")

    return vectorstore