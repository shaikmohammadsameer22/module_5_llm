"""
UI module for the Streamlit application.
Handles page configuration, sidebar, and chat display.
"""

import streamlit as st
import json
from datetime import datetime

from groq_client import GroqClient
from prompts import BASE_PROMPT


def setup_page():
    """Set up the Streamlit page configuration."""
    st.set_page_config(page_title="Groq AI Assistant", layout="wide")
    st.title("🤖 Groq AI Assistant")
    st.caption("LLM + Tool Calling Chatbot")


def setup_sidebar():
    """Set up the sidebar with settings and tools."""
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


def display_chat():
    """Display the chat messages."""
    for message in st.session_state.messages:
        if message["role"] == "user":
            with st.chat_message("user"):
                st.markdown(message["content"])
        elif message["role"] == "assistant":
            with st.chat_message("assistant"):
                st.markdown(message["content"])


def get_user_input():
    """Get user input from chat input."""
    return st.chat_input("Ask something...")