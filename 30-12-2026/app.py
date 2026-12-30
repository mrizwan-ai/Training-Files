from groq import Groq
import streamlit as st
import os
from dotenv import load_dotenv
from tools import weather_tool,calculator
import json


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

# Function registry
available_functions = {
    "weather_tool": weather_tool,
    "calculator": calculator
}

# Tool Schemas

tools=[
    {
  "type": "function",
  "function": {
    "name": "weather_tool",
    "description": "Retrieve the current temperature of a specified city using the Open-Meteo API.",
    "parameters": {
      "type": "object",
      "properties": {
        "city_name": {
          "type": "string",
          "description": "The city name to find temperature"
        }
      },
      "required": ["city_name"]
    }
  }
},

  {
  "type": "function",
  "function": {
    "name": "calculator",
    "description": "Evaluate a mathematical expression and return its calculated result.",
    "parameters": {
      "type": "object",
      "properties": {
        "exp": {
          "type": "string",
          "description": "The expression to be evaluated"
        }
      },
      "required": ["exp"]
    }
  }
}
]


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept user input
if prompt := st.chat_input("How can I help you?"):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    messages = [system_message]
    messages.extend(st.session_state.messages)

    with st.chat_message("assistant"):

        try:
            # First API call: Ask Groq to select a tool if required
            response = client.chat.completions.create(
                model=os.getenv("MODEL_NAME"),
                messages=messages,
                temperature=1,
                max_completion_tokens=2048,
                stream=False,
                tools=tools,
                tool_choice="auto"
            )
             

            assistant_message = response.choices[0].message

            # Check whether Groq requested a tool
            if assistant_message.tool_calls:

                # Preserve the assistant's original tool-call message
                messages.append(
                    assistant_message.model_dump(exclude_none=True)
                )

                # Execute each requested tool
                for tool_call in assistant_message.tool_calls:

                    function_name = tool_call.function.name

                    st.caption(f"Tool used: {function_name}")

                    try:
                        # Check whether the requested function exists
                        if function_name not in available_functions:
                            raise ValueError(
                                f"Unknown tool: {function_name}"
                            )

                        # Extract and parse function arguments
                        function_args = json.loads(
                            tool_call.function.arguments
                        )

                        # Retrieve and execute the Python function
                        function_to_call = available_functions[function_name]

                        result = function_to_call(**function_args)

                    except Exception as e:
                        result = json.dumps({"error": str(e)})

                    # Send the tool execution result back to Groq
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": function_name,
                        "content": str(result)
                    })

                # Second API call: Generate the final response
                final_completion = client.chat.completions.create(
                    model=os.getenv("MODEL_NAME"),
                    messages=messages,
                    temperature=1,
                    max_completion_tokens=2048,
                    stream=False
                )

                final_response = (
                    final_completion.choices[0].message.content
                )

            else:
                # No tool required
                final_response = assistant_message.content

            # Display and save the final response
            if final_response:
                st.markdown(final_response)
            else:
                final_response = "I couldn't generate a response."
                st.warning(final_response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": final_response
            })

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")


if st.sidebar.button("Clear Conversation"):
    st.session_state.messages = []
