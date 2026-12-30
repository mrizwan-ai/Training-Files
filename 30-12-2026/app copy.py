
import streamlit as st
from groq_example import Groq
import os
from dotenv import load_dotenv

# Load variables from .env into the environment
load_dotenv()

st.title("Rizwan's Chatbot")

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Configurable system prompt 
system_prompt = st.sidebar.text_area(
    "System Prompt",
    value="You are a helpful AI assistant."
)

system_message = {
    "role": "system",
    "content": system_prompt
}

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Function to handle streaming response
def generate_response(stream):
    for chunk in stream:
        content = chunk.choices[0].delta.content
        if content:
            yield content


# Accept user input
if prompt := st.chat_input("How can I help you?"):

    # Add user message to chat history
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Display user message
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)

    messages = [system_message]
    messages.extend(st.session_state.messages)

    # Generate assistant response
    with st.chat_message("assistant"):

        stream = client.chat.completions.create(
            model=os.getenv("MODEL_NAME"),
            messages=messages,
            temperature=1,
            max_completion_tokens=2048,
            stream=True
        )

        response = st.write_stream(generate_response(stream))

    # Save assistant response to chat history
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

if st.sidebar.button('Clear Conversation'):
    st.session_state.messages=[]

