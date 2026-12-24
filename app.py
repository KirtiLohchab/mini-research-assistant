import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent

from tools import fetch_webpage

load_dotenv()

st.title("Mini AI Research Assistant")

st.write("Research any website using Gemini AI and LangChain.")


# Create Gemini Agent
@st.cache_resource
def create_research_agent():

    model = init_chat_model("gemini-3.5-flash-lite", model_provider="google-genai")

    agent = create_agent(
        model=model,
        tools=[fetch_webpage],
        system_prompt=(
            "You are a website research assistant. "
            "Always use fetch_webpage to read the provided website. "
            "Answer questions based on website content. "
            "Explain answers in simple Hinglish. "
            "Do not make up information."
        ),
    )

    return agent


agent = create_research_agent()


# Initialize Chat History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# User Inputs
url = st.text_input("Enter Website URL")

question = st.text_input("Ask your Question")

if st.button("Start Research"):

    if not url.strip() or not question.strip():

        st.warning("Please enter URL and question.")

    else:

        user_message = f"Read this website: {url}\n" f"Answer this question: {question}"

        try:

            with st.spinner("Researching website..."):

                messages = st.session_state.chat_history + [
                    {"role": "user", "content": user_message}
                ]

                response = agent.invoke({"messages": messages})

                answer = response["messages"][-1].text

            # Save conversation
            st.session_state.chat_history.append(
                {"role": "user", "content": user_message}
            )

            st.session_state.chat_history.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as error:

            st.error(f"Something went wrong: {error}")


# Display Chat History
st.divider()

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.write(message["content"])
