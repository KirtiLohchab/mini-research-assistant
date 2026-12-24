import sys
from urllib.parse import urlparse

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent

from tools import fetch_webpage

# Load environment variables
load_dotenv()


# Initialize Gemini model
model = init_chat_model("gemini-3.5-flash-lite", model_provider="google-genai")


# Create AI research agent
agent = create_agent(
    model=model,
    tools=[fetch_webpage],
    system_prompt=(
        "You are a website research assistant. "
        "Whenever the user provides a website URL and asks a question "
        "or requests a summary, you MUST use fetch_webpage to read "
        "that website first. "
        "You can perform the following tasks: "
        "1. Answer questions based on website content. "
        "2. Summarize the webpage. "
        "3. Explain complex topics in simple Hinglish. "
        "4. Extract important key points from the webpage. "
        "Always answer in simple Hinglish. "
        "Use only the fetched website content. "
        "Never make up information. "
        "If the requested information is not available "
        "on the website, clearly say so. "
        "Use previous conversation messages to understand "
        "follow-up questions and maintain conversation context."
    ),
)


# Get website URL
url = input("Enter website URL: ").strip()


# Validate URL
if not url:
    print("Error: Please enter a website URL.")
    sys.exit(1)


parsed_url = urlparse(url)

if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
    print("Error: Invalid URL. Enter a URL starting with http:// or https://")
    sys.exit(1)


# Start research assistant
print("\nWebsite Research Assistant is ready!")
print("Ask multiple questions about this website.")
print("Type 'exit' to quit.\n")


# Store conversation history
chat_history = []


# Continuous question-answer loop
while True:

    question = input("Ask your question: ").strip()

    # Exit condition
    if question.lower() == "exit":
        print("Research Assistant closed.")
        break

    # Handle empty question
    if not question:
        print("Please enter a question.\n")
        continue

    # Prepare user message
    user_message = f"Read this website: {url}\n\n" f"Question: {question}"

    # Add user question to conversation history
    chat_history.append({"role": "user", "content": user_message})

    try:

        # Invoke agent with complete conversation history
        result = agent.invoke({"messages": chat_history})

        # Get final AI response
        answer = result["messages"][-1].text

        # Store AI response in conversation history
        chat_history.append({"role": "assistant", "content": answer})

        print("\nAssistant:", answer)
        print()

    except Exception as error:

        # Remove failed question from history
        chat_history.pop()

        print(f"\nError: Something went wrong: {error}\n")
