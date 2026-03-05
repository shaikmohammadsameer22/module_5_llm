import streamlit as st
import json

from groq_client import GroqClient
from prompts import (
    BASE_PROMPT,
    MULTI_TOOL_SELECTION_PROMPT_TEMPLATE,
    TOOL_RESPONSE_TEMPLATE,
    TOOL_INSTRUCTIONS
)
from services.tool_router import execute_tool


st.set_page_config(page_title="Groq Chatbot", layout="centered")
st.title("Groq Chatbot")

groq = GroqClient()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": BASE_PROMPT}
    ]


if st.button("Clear Chat"):
    st.session_state.messages = [
        {"role": "system", "content": BASE_PROMPT}
    ]
    st.rerun()


for message in st.session_state.messages:
    if message["role"] == "user":
        with st.chat_message("user"):
            st.markdown(message["content"])
    elif message["role"] == "assistant":
        with st.chat_message("assistant"):
            st.markdown(message["content"])

user_query = st.chat_input("Ask me anything...")

if user_query:

    # Append user message to session
    st.session_state.messages.append(
        {"role": "user", "content": user_query}
    )

    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:

                with open("tools/tool.json", "r") as f:
                    tools = json.load(f)

                tool_schema = json.dumps(tools, indent=2)

                multi_tool_selection_prompt = (
                    MULTI_TOOL_SELECTION_PROMPT_TEMPLATE.format(
                        tool_schema=tool_schema,
                        user_query=user_query
                    )
                )

                selection_messages = [
                    {"role": "system", "content": BASE_PROMPT},
                    {"role": "user", "content": multi_tool_selection_prompt}
                ]

                tool_response = groq.get_response(selection_messages)

                try:
                    tool_calls = json.loads(tool_response)
                except Exception:
                    tool_calls = []


                if not tool_calls:
                    response = groq.get_response(
                        st.session_state.messages
                    )


                else:
                    tool_data = {}
                    tool_instructions = {}

                    for call in tool_calls:
                        tool_name = call.get("tool")
                        params = call.get("parameters", {})

                        tool_data[tool_name] = execute_tool(
                            tool_name,
                            params
                        )

                        tool_instructions[tool_name] = (
                            TOOL_INSTRUCTIONS.get(
                                tool_name,
                                "No instructions available."
                            )
                        )

                    final_prompt = TOOL_RESPONSE_TEMPLATE.format(
                        base_prompt=BASE_PROMPT,
                        tool_instruction="\n\n".join(
                            tool_instructions.values()
                        ),
                        tool_data=tool_data,
                        user_query=user_query
                    )

                    final_messages = (
                        st.session_state.messages +
                        [{"role": "user", "content": final_prompt}]
                    )

                    response = groq.get_response(final_messages)

                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )

                st.markdown(response)

            except Exception as e:
                st.error(f"Error: {str(e)}")