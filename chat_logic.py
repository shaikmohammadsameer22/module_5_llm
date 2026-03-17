"""
Chat logic module for handling user queries and tool execution.
"""

import json
import time
import streamlit as st

from groq_client import GroqClient
from prompts import (
    BASE_PROMPT,
    MULTI_TOOL_SELECTION_PROMPT_TEMPLATE,
    TOOL_RESPONSE_TEMPLATE,
    TOOL_INSTRUCTIONS
)
from services.tool_router import execute_tool
from schemas import ToolCall
from pydantic import ValidationError


def handle_user_query(user_query, groq_client):
    """Handle the user's query, execute tools if needed, and get response."""
    st.session_state.messages.append(
        {"role": "user", "content": user_query}
    )

    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                with open("tools/tool.json") as f:
                    tools = json.load(f)

                tool_schema = json.dumps(tools, indent=2)
                # tool selection prompt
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

                tool_response = groq_client.get_response(selection_messages)

                try:
                    tool_calls = json.loads(tool_response)
                except:
                    tool_calls = []

                # Validate tool calls using Pydantic schema
                if tool_calls:
                    try:
                        for call in tool_calls:
                            ToolCall(**call)  # Validates each call
                    except ValidationError as e:
                        st.error(f"Invalid tool call format: {e}")
                        tool_calls = []  # Reset to empty if validation fails

                # ---------- NO TOOL ----------

                if not tool_calls:
                    response = groq_client.get_response(
                        st.session_state.messages
                    )

                # ---------- TOOL EXECUTION ----------

                else:
                    tool_data = {}
                    tool_instructions = {}

                    for call in tool_calls:
                        tool_name = call.get("tool")
                        params = call.get("parameters", {})

                        result = execute_tool(tool_name, params)

                        tool_data[tool_name] = result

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

                    response = groq_client.get_response(final_messages)

                # ---------- STREAMING RESPONSE ----------

                placeholder = st.empty()

                text = ""

                for word in response.split():
                    text += word + " "

                    placeholder.markdown(text)

                    time.sleep(0.02)

                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )

            except Exception as e:
                st.error(str(e))