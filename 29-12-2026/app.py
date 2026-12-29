
import streamlit as st
from groq import Groq
from pydantic import BaseModel, ValidationError
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

st.title("Rizwan's Chatbot")


# creation of Pydantic Model

class ResumeInformation(BaseModel):
    name: str | None = None
    education: str | None = None
    skills: list[str] | None = None
    work: str | None = None

# sidebar Configuration

response_type = st.sidebar.radio(
    "Select Response Mode",
    ["Normal Response", "Structured JSON Response"]
)

system_prompt = st.sidebar.text_area(
    "System Prompt",
    value="You are a helpful AI assistant."
)

if st.sidebar.button("Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

system_message = {
    "role": "system",
    "content": system_prompt
}

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

def generate_response(stream):
    for chunk in stream:
        content = chunk.choices[0].delta.content
        if content:
            yield content

if prompt := st.chat_input("How can I help you?"):

    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)


    # Normal Response 
    

    if response_type == "Normal Response":

        messages = [system_message]
        messages.extend(st.session_state.messages)

        with st.chat_message("assistant"):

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


    # -----------------------------
    # Structured JSON Response Mode
    # -----------------------------

    elif response_type == "Structured JSON Response":

        extraction_messages = [
            {
                "role": "system",
                "content": """
                You are a resume information extraction assistant.

                Extract the following information:
                - name
                - education
                - skills
                - work

                Return a valid JSON object containing exactly
                these four fields.

                Use null if information is missing.
                Do not invent information.
                """
            },
            {
                "role": "user",
                "content": prompt
            }
        ]

        with st.chat_message("assistant"):

            groq_response = client.chat.completions.create(
                model=os.getenv("MODEL_NAME"),
                messages=extraction_messages,
                temperature=0,
                max_completion_tokens=2048,
                stream=False,
                response_format={"type": "json_object"}
            )

            # Extract JSON string
            json_response = groq_response.choices[0].message.content

            # Validate JSON using Pydantic
            try:
                resume = ResumeInformation.model_validate_json(
                    json_response
                )

                st.subheader("Extracted Resume Information")
                st.write("**Name:**", resume.name or "Not found")
                st.write("**Education:**", resume.education or "Not found")
                st.write("**Skills:**", resume.skills or "Not found")
                st.write("**Work Experience:**", resume.work or "Not found")

                response = resume.model_dump_json(indent=2)

            except ValidationError as e:
                st.error("The generated JSON did not match the expected structure.")
                st.write(e)
                response = "Resume extraction failed validation."
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
