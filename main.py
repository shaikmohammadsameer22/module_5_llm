"""
Main entry point for the Groq AI Assistant Streamlit application.
Modular structure with UI and chat logic separated.
"""

import streamlit as st

from groq_client import GroqClient
from prompts import BASE_PROMPT
from ui import setup_page, setup_sidebar, display_chat, get_user_input
from chat_logic import handle_user_query


def main():
    """Main function to run the Streamlit app."""
    setup_page()

    # Initialize Groq client
    groq = GroqClient()

    # Initialize session state
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "system", "content": BASE_PROMPT}
        ]

    # Set up sidebar
    setup_sidebar()

    # Display chat
    display_chat()

    # Get user input
    user_query = get_user_input()

    # Handle user query
    if user_query:
        handle_user_query(user_query, groq)


if __name__ == "__main__":
    main()