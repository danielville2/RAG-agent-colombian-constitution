from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

CHROMA_PATH = "vectorstore"
PDF_PATH = "data/colombian_constitution.pdf"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


def ingest():
    print(f"Loading {PDF_PATH}...")
    documents = PyPDFLoader(PDF_PATH).load()

    chunks = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    ).split_documents(documents)

    print(f"Generating embeddings for {len(chunks)} chunks from {len(documents)} pages...")

    Chroma.from_documents(
        documents=chunks,
        embedding=OpenAIEmbeddings(model="text-embedding-3-large"),
        persist_directory=CHROMA_PATH
    )

    print("Ingestion complete. Vector store saved to:", CHROMA_PATH)
