from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def process_pdf(file_path: str):
    """
    Load a PDF file and split it into text chunks suitable for embeddings.
    """

    # Load PDF pages
    loader = PyPDFLoader(file_path)
    pages = loader.load()

    # Split text into overlapping chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    documents = text_splitter.split_documents(pages)

    return documents
