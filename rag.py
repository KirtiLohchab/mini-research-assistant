from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()


def load_pdf(file_paths):
    """Load multiple PDF files and return their pages as documents."""

    documents = []

    for file_path in file_paths:
        loader = PyPDFLoader(file_path)
        pdf_documents = loader.load()

        documents.extend(pdf_documents)

    return documents


def split_documents(documents):
    """Split documents into smaller chunks."""

    splitter = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=200)

    chunks = splitter.split_documents(documents)

    return chunks


def create_vector_store(chunks):
    """Convert chunks into embeddings and store them in FAISS."""

    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

    vector_store = FAISS.from_documents(documents=chunks, embedding=embeddings)

    return vector_store


def save_vector_store(vector_store):

    vector_store.save_local("vector_store")

    print("Vector store saved successfully.")


def load_vector_store():

    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

    vector_store = FAISS.load_local(
        "vector_store", embeddings, allow_dangerous_deserialization=True
    )

    print("Vector store loaded successfully.")

    return vector_store


def create_retriever(vector_store):
    """Create a retriever to search relevant document chunks."""

    retriever = vector_store.as_retriever(search_kwargs={"k": 5})

    return retriever


def create_rag_chain(retriever):
    """Create a RAG chain to answer questions using retrieved documents."""

    model = init_chat_model("gemini-3.5-flash-lite", model_provider="google-genai")

    prompt = ChatPromptTemplate.from_template("""
    You are a helpful research assistant.

    Answer the question using only the provided context.
    If the answer is not available in the context, say you don't know.

    Context:
    {context}

    Question:
    {question}
    """)

    def format_docs(documents):

        return "\n\n".join(document.page_content for document in documents)

    rag_chain = (
        {"context": retriever | format_docs, "question": lambda question: question}
        | prompt
        | model
        | StrOutputParser()
    )

    return rag_chain


def create_rag_pipeline(file_paths):
    """Build or update the RAG pipeline using multiple PDFs."""

    if os.path.exists("vector_store/index.faiss") and os.path.exists(
        "vector_store/index.pkl"
    ):
        vector_store = load_vector_store()

        # Find PDFs already present in the vector store
        existing_sources = set()

        for doc_id in vector_store.index_to_docstore_id.values():
            document = vector_store.docstore.search(doc_id)

            if document:
                source = document.metadata.get("source", "")
                existing_sources.add(os.path.abspath(source))

        # Select only new PDFs
        new_file_paths = [
            path for path in file_paths if os.path.abspath(path) not in existing_sources
        ]

        if new_file_paths:
            documents = load_pdf(new_file_paths)
            chunks = split_documents(documents)

            vector_store.add_documents(chunks)
            save_vector_store(vector_store)

    else:
        documents = load_pdf(file_paths)
        chunks = split_documents(documents)

        vector_store = create_vector_store(chunks)
        save_vector_store(vector_store)

    retriever = create_retriever(vector_store)
    rag_chain = create_rag_chain(retriever)

    return rag_chain


def create_rag_chain_from_documents(documents):
    """Create a RAG chain from any list of LangChain documents."""

    chunks = split_documents(documents)

    vector_store = create_vector_store(chunks)

    retriever = create_retriever(vector_store)

    rag_chain = create_rag_chain(retriever)

    return rag_chain
