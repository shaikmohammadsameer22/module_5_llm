"""
Main Streamlit application that wires the UI to the Groq AI client and tool router.
Handles session state, message display, and user input.
"""

import streamlit as st
import json
import time
from datetime import datetime

from groq_client import GroqClient
from prompts import (
    BASE_PROMPT,
    MULTI_TOOL_SELECTION_PROMPT_TEMPLATE,
    TOOL_RESPONSE_TEMPLATE,
    TOOL_INSTRUCTIONS
)
from services.tool_router import execute_tool


st.set_page_config(page_title="Groq AI Assistant", layout="wide")

st.title("🤖 Groq AI Assistant")
st.caption("LLM + Tool Calling Chatbot")


groq = GroqClient()


if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": BASE_PROMPT}
    ]


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.header("⚙ Settings")

    model = st.selectbox(
        "Model",
        ["llama3-70b-8192", "llama3-8b-8192"]
    )

    

    st.divider()

    st.subheader("Available Tools")

    try:
        with open("tools/tool.json") as f:
            tools = json.load(f)

        for tool in tools:
            st.write("•", tool["name"])

    except:
        st.write("No tools found")

    st.divider()

    st.subheader(" Chat History")

    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.write(msg["content"][:40])

    st.divider()

    st.metric("Messages", len(st.session_state.messages))


    # -------- EXPORT CHAT --------

    chat_export = json.dumps(
        st.session_state.messages,
        indent=2
    )

    st.download_button(
        label="⬇ Export Conversation",
        data=chat_export,
        file_name=f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = [
            {"role": "system", "content": BASE_PROMPT}
        ]
        st.rerun()


# ---------------- CHAT DISPLAY ----------------

for message in st.session_state.messages:

    if message["role"] == "user":

        with st.chat_message("user"):
            st.markdown(message["content"])

    elif message["role"] == "assistant":

        with st.chat_message("assistant"):
            st.markdown(message["content"])


user_query = st.chat_input("Ask something...")


# ---------------- MAIN CHAT LOGIC ----------------

if user_query:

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
                #tool selection prompt 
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
                except:
                    tool_calls = []


                # ---------- NO TOOL ----------

                if not tool_calls:

                    response = groq.get_response(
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

                        # -------- TOOL CARD --------

                        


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