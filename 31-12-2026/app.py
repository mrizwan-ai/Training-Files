import streamlit as st
from groq import Groq
import os
import hashlib
from dotenv import load_dotenv
from pypdf import PdfReader


# Load environment variables
load_dotenv()

st.title("Rizwan's Chatbot")


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "summary" not in st.session_state:
    st.session_state.summary = ""

if "document_id" not in st.session_state:
    st.session_state.document_id = ""


# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# System prompt configuration
system_prompt = st.sidebar.text_area(
    "System Prompt",
    value="""
    You are a document-based AI assistant.

    Follow these instructions:
    1. Answer questions using the uploaded document content.
    2. Do not invent information or make assumptions.
    3. If the requested information is not available in the documents,
    clearly state that the information is not available.
    4. Provide clear and concise answers.
    5. Do not present unsupported information as facts.
    """
)


# File uploader
uploaded_files = st.sidebar.file_uploader(
    "Upload PDF or TXT files",
    accept_multiple_files=True,
    type=["pdf", "txt"]
)


all_data = []


# Iterate through uploaded files
for uploaded_file in uploaded_files:

    extracted_text = ""
    data = {}

    # Extract TXT content
    if uploaded_file.type == "text/plain":
        try:
            extracted_text = uploaded_file.read().decode("utf-8")

        except UnicodeDecodeError as e:
            st.error(
                f"Error decoding {uploaded_file.name}: {e}"
            )
            continue

    # Extract PDF content
    elif uploaded_file.type == "application/pdf":
        try:
            reader = PdfReader(uploaded_file)

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    extracted_text += page_text + "\n"

        except Exception as e:
            st.error(
                f"Error processing {uploaded_file.name}: {e}"
            )
            continue

    else:
        st.warning(f"Unsupported file: {uploaded_file.name}")
        continue

    # Validate extracted content
    if not extracted_text.strip():
        st.warning(
            f"No extractable text found in {uploaded_file.name}."
        )
        continue

    # Store document information
    data["name"] = uploaded_file.name
    data["content"] = extracted_text

    all_data.append(data)


# Display extracted documents
if all_data:
    st.subheader("Uploaded Documents")

    for document in all_data:
        with st.expander(document["name"]):
            st.text(document["content"])


# Combine all document content
document_context = "\n\n".join(
    [
        f"Document: {doc['name']}\n{doc['content']}"
        for doc in all_data
    ]
)


# Generate document identifier
document_id = hashlib.md5(
    document_context.encode("utf-8")
).hexdigest()


# Automatically summarize uploaded documents
if document_context and document_id != st.session_state.document_id:

    try:
        with st.spinner("Generating document summary..."):

            summary_response = client.chat.completions.create(
                model=os.getenv("MODEL_NAME"),
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a document summarization assistant. "
                            "Summarize the provided document clearly, "
                            "highlighting its main topics and important points."
                        )
                    },
                    {
                        "role": "user",
                        "content": document_context
                    }
                ],
                temperature=0.3,
                max_completion_tokens=2048
            )

            st.session_state.summary = (
                summary_response.choices[0].message.content
            )

            st.session_state.document_id = document_id

    except Exception as e:
        st.error(f"Error generating summary: {e}")


# Display document summary
if st.session_state.summary and document_context:
    st.subheader("Document Summary")
    st.write(st.session_state.summary)


# Function to extract text from streaming chunks
def generate_response(stream):
    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content


# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Clear conversation
if st.sidebar.button("Clear Conversation"):
    st.session_state.messages = []
    st.rerun()


# Accept user input
if prompt := st.chat_input("Ask something about your documents..."):

    # Save and display user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)


    # Prepare messages for Groq API
    messages = [
        {
            "role": "system",
            "content": (
                f"{system_prompt}\n\n"
                f"Uploaded Document Context:\n{document_context}"
            )
        },
        *st.session_state.messages
    ]


    # Generate assistant response
    with st.chat_message("assistant"):

        try:
            stream = client.chat.completions.create(
                model=os.getenv("MODEL_NAME"),
                messages=messages,
                temperature=1,
                max_completion_tokens=2048,
                stream=True
            )

            response = st.write_stream(
                generate_response(stream)
            )

        except Exception as e:
            st.error(f"Error generating response: {e}")
            response = "Sorry, I encountered an error."


    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
