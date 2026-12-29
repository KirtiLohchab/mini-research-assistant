# 🔍 Mini AI Research Assistant

An AI-powered research assistant built using **Python, LangChain, Google Gemini, Streamlit, and FAISS**.

The application allows users to upload PDF documents, provide website URLs, and ask questions using natural language.

It combines **Retrieval-Augmented Generation (RAG)** for PDF-based question answering with website content extraction and a LangChain AI Agent to generate context-aware answers from available sources.

## 🚀 Features

- **PDF Research:** Upload one or multiple PDF documents and ask questions about their content.
- **Website Research:** Provide a website URL to extract and analyze its readable content.
- **RAG Pipeline:** Uses document loading, text splitting, embeddings, and vector search for PDF retrieval.
- **FAISS Vector Store:** Stores document embeddings and retrieves relevant chunks.
- **Combined Source Search:** Searches both PDF documents and website content when both are provided.
- **AI-Powered Answers:** Uses Google Gemini to understand questions and synthesize information.
- **LangChain Agent:** Uses an AI agent to orchestrate the research tool.
- **Conversational History:** Maintains previous questions and answers during the session.
- **Context-Aware Follow-ups:** Supports follow-up questions using conversation history.
- **Error Handling:** Handles website fetching failures, invalid responses, and source-processing errors.
- **Streamlit UI:** Provides an interactive web interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM orchestration, agents, and tools |
| Google Gemini | Language model and embeddings |
| Streamlit | Web application interface |
| FAISS | Vector storage and similarity search |
| PyPDF | PDF document loading |
| LangChain Text Splitters | Document chunking |
| Requests | Website content fetching |
| BeautifulSoup | HTML parsing and content extraction |
| Python-dotenv | Environment variable management |

## 🏗️ Project Architecture

```text
             Streamlit UI
                  |
                  v
                app.py
                  |
                  v
             Gemini Agent
                  |
                  v
          search_all_sources
             (tools.py)
                  |
          +-------+-------+
          |               |
          v               v
      PDF RAG         Website Fetch
          |               |
          v               v
      PyPDFLoader       Requests
          |               |
          v               v
     Text Splitting    BeautifulSoup
          |
          v
      Embeddings
          |
          v
      FAISS Search
          |
          +-------+-------+
                  |
                  v
         Combined Search Results
                  |
                  v
           Gemini Agent
                  |
                  v
          Final AI Answer
                  |
                  v
             Streamlit UI
```

## 📂 Project Structure

```text
mini-research-assistant/
│
├── documents/          # Sample PDF documents
│
├── app.py              # Streamlit application and Agent setup
├── rag.py              # PDF loading, chunking, embeddings and RAG pipeline
├── tools.py            # Website fetching and combined search tool│
├── .env                # API key configuration
├── .gitignore          # Git ignored files
├── requirements.txt    # Project dependencies
├── pyproject.toml      # Project configuration
├── uv.lock             # Dependency lock file
└── README.md           # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd mini-research-assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your actual Google Gemini API key.

### 7. Run the application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 💡 How to Use

1. Launch the application.
2. Upload one or multiple PDF documents.
3. Enter a website URL (optional).
4. Wait for the PDF processing and source initialization to complete.
5. Enter a question related to your uploaded documents or website.
6. The research tool searches the available sources.
7. Gemini generates an answer using the retrieved information.
8. Ask follow-up questions using the conversation history.

The application supports PDF-only, website-only, and combined PDF + website research.

## 🧠 Key Concepts Demonstrated

This project demonstrates practical implementation of:

- Large Language Model (LLM) integration.
- Google Gemini model initialization.
- LangChain Agent creation using `create_agent`.
- Custom tool creation using LangChain.
- Tool invocation and orchestration.
- Retrieval-Augmented Generation (RAG).
- PDF document loading and processing.
- Recursive text splitting and chunking.
- Text embeddings using Gemini.
- Vector storage and similarity search using FAISS.
- Website content extraction using Requests and BeautifulSoup.
- Combining information from multiple sources.
- Prompt engineering and system instructions.
- Conversation history using Streamlit session state.
- Error handling for external website requests.

## 🔮 Future Improvements

- Add source citations and page references.
- Support multiple website URLs.
- Improve website extraction for dynamic webpages.
- Add persistent conversation storage.
- Deploy the application online.

## 👩‍💻 Author

Developed as a hands-on project to explore Python, LangChain, Retrieval-Augmented Generation (RAG), AI Agents, Google Gemini, and Generative AI application development.