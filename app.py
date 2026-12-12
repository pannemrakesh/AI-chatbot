
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
client = genai.Client(api_key=API_KEY)

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Chatbot")
st.write("Ask me anything!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
prompt = st.chat_input("Type your message here...")

if prompt:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        # Convert chat history to Gemini format
        history = []

        for message in st.session_state.messages:
            role = "user" if message["role"] == "user" else "model"

            history.append({
                "role": role,
                "parts": [{"text": message["content"]}]
            })

        # Generate AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=history
                )

                answer = response.text
                st.markdown(answer)

        # Save AI response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        st.error(f"Something went wrong: {e}")
