# 🔍 Mini AI Research Assistant

An AI-powered web research assistant built using **Python, LangChain, Google Gemini, and Streamlit**.

Ask questions about any website and get AI-generated answers based on its content. The application uses a LangChain agent with a custom web-fetching tool to retrieve website content and generate responses in simple Hinglish.

## 🚀 Features

- **Website Research:** Enter a website URL and ask questions about its content.
- **AI-Powered Answers:** Uses Google Gemini to understand and answer questions.
- **LangChain Agent:** Uses LangChain to orchestrate the LLM and custom tools.
- **Custom Web Tool:** Fetches website content using Requests and BeautifulSoup.
- **Conversational History:** Displays previous questions and answers.
- **Context-Aware Follow-ups:** Uses previous conversation messages to understand follow-up questions.
- **Streamlit UI:** Simple and interactive web interface.
- **Clear Chat:** Clear the current conversation history.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent creation and orchestration |
| Google Gemini | Large Language Model |
| Streamlit | Web interface |
| Requests | Fetch website content |
| BeautifulSoup | HTML parsing |
| Python-dotenv | Environment variable management |

## 🏗️ Project Architecture

```text
Mini AI Research Assistant
          |
          v
     Streamlit UI
          |
          v
      app.py
          |
          v
   LangChain Agent
          |
          v
     Gemini Model
          |
          v
    Custom Web Tool
      (tools.py)
          |
          v
    Website Content
          |
          v
    AI Generated Answer
          |
          v
    Streamlit UI
```

## 📂 Project Structure

```text
mini-research-assistant/
│
├── app.py              # Streamlit application
├── main.py             # CLI-based agent application
├── tools.py            # Custom website fetching tool
├── .env                # API key configuration
├── .gitignore          # Git ignored files
└── requirements.txt    # Project dependencies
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

**Windows:**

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

The application will open in your browser at:

```text
http://localhost:8501
```

## 💡 How to Use

1. Open the application.
2. Enter a valid website URL.
3. Enter your research question.
4. Click **Start Research**.
5. Wait for Gemini to process the website content.
6. View the generated answer.
7. Ask follow-up questions using the conversation history.
8. Use Clear Chat to start a new conversation.

## 🧠 Key Concepts Demonstrated

This project demonstrates practical implementation of:

- LLM integration with Google Gemini.
- LangChain model initialization.
- AI agent creation using `create_agent`.
- Custom tool creation and tool invocation.
- System prompts and agent instructions.
- Website content extraction.
- Agent invocation using `agent.invoke()`.
- Conversation history and contextual follow-up questions.
- Streamlit session state and UI development.

## 🔮 Future Improvements

- Support multiple website URLs.
- Add PDF document research.
- Improve website content extraction.
- Add source references to generated answers.
- Persistent conversation storage.
- Deploy the application online.

## 👩‍💻 Author

Developed as a hands-on learning project to explore Python, LangChain, LLM integration, AI agents, and Generative AI application development.