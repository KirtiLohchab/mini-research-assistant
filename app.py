import streamlit as st
import tempfile
import os
import hashlib

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent

from rag import load_pdf, create_rag_chain_from_documents
from tools import create_research_tool

load_dotenv()

st.title("Mini AI Research Assistant")
st.write("Ask questions from your PDFs and websites using Gemini AI.")


# Initialize session state
defaults = {
    "pdf_rag_chain": None,
    "agent": None,
    "chat_history": [],
    "processed_pdf_signature": None,
    "processed_agent_signature": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Source inputs
st.subheader("Add Your Sources")

uploaded_files = st.file_uploader(
    "Upload PDF Documents", type=["pdf"], accept_multiple_files=True
)

url = st.text_input("Enter Website URL").strip()


# Generate PDF signature
file_data = []

if uploaded_files:
    for uploaded_file in uploaded_files:
        file_data.append((uploaded_file.name, uploaded_file.getvalue()))

pdf_hash = hashlib.sha256()

for filename, content in file_data:
    pdf_hash.update(filename.encode())
    pdf_hash.update(content)

current_pdf_signature = pdf_hash.hexdigest() if file_data else None


# Generate overall source signature
source_hash = hashlib.sha256()
source_hash.update((current_pdf_signature or "").encode())
source_hash.update(url.encode())

current_agent_signature = source_hash.hexdigest()


# Process sources automatically
if file_data or url:

    try:

        if url and not url.startswith(("http://", "https://")):
            raise ValueError("Website URL must start with http:// or https://")

        # Process PDF only when PDF changes
        if current_pdf_signature != st.session_state.processed_pdf_signature:

            st.session_state.pdf_rag_chain = None

            if file_data:

                with st.spinner("Processing PDF and creating embeddings..."):

                    pdf_paths = []

                    try:
                        for filename, content in file_data:

                            temp_file = tempfile.NamedTemporaryFile(
                                delete=False, suffix=".pdf"
                            )

                            temp_file.write(content)
                            temp_file.close()

                            pdf_paths.append(temp_file.name)

                        pdf_documents = load_pdf(pdf_paths)

                        st.session_state.pdf_rag_chain = (
                            create_rag_chain_from_documents(pdf_documents)
                        )

                    finally:
                        for path in pdf_paths:
                            if os.path.exists(path):
                                os.remove(path)

            st.session_state.processed_pdf_signature = current_pdf_signature

        # Recreate Agent when sources change
        if current_agent_signature != st.session_state.processed_agent_signature:

            research_tool = create_research_tool(
                pdf_rag_chain=st.session_state.pdf_rag_chain,
                website_url=url if url else None,
            )

            model = init_chat_model(
                "gemini-3.5-flash-lite", model_provider="google-genai"
            )

            st.session_state.agent = create_agent(
                model=model,
                tools=[research_tool],
                system_prompt=(
                    "You are an AI research assistant. "
                    "Always call search_all_sources before answering factual questions. "
                    "The tool searches the available PDF and website sources. "
                    "Use only information returned by the tool. "
                    "If one source fails, answer using the other available source "
                    "and clearly mention the failed source. "
                    "If both sources fail or no sources are available, "
                    "clearly report the error and do not use general knowledge. "
                    "Never ask the user to provide a URL if a website URL "
                    "has already been configured. "
                    "Do not invent information. "
                    "Explain answers in simple English."
                ),
            )

            st.session_state.processed_agent_signature = current_agent_signature
            st.session_state.chat_history = []

        st.success("Sources are ready! You can now ask questions.")

    except Exception as error:
        st.session_state.agent = None
        st.session_state.processed_agent_signature = None
        st.error(f"Source processing failed: {error}")


# Clear sources when all inputs are removed
else:

    if st.session_state.processed_agent_signature is not None:

        st.session_state.pdf_rag_chain = None
        st.session_state.agent = None
        st.session_state.chat_history = []
        st.session_state.processed_pdf_signature = None
        st.session_state.processed_agent_signature = None


# Chat interface
if st.session_state.agent:

    st.divider()
    st.subheader("Ask Your Research Question")

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask a question about your sources...")

    if question:

        st.session_state.chat_history.append({"role": "user", "content": question})

        with st.chat_message("user"):
            st.markdown(question)

        try:

            with st.chat_message("assistant"):

                with st.spinner("Researching..."):

                    response = st.session_state.agent.invoke(
                        {"messages": st.session_state.chat_history}
                    )

                    # Debug: Check actual tool calls
                    for message in response["messages"]:
                        if getattr(message, "tool_calls", None):
                            for tool_call in message.tool_calls:
                                st.write("Tool Called:", tool_call["name"])

                    raw_answer = response["messages"][-1].content

                    if isinstance(raw_answer, list):

                        answer = "\n".join(
                            block["text"]
                            for block in raw_answer
                            if isinstance(block, dict) and block.get("type") == "text"
                        )

                    else:
                        answer = str(raw_answer)

                    st.markdown(answer)

            st.session_state.chat_history.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as error:
            st.error(f"Something went wrong: {error}")
