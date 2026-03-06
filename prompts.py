"""
Module containing prompt templates and instructions used by the chatbot.
Defines base prompts, tool instructions, and other templated messages.
"""

# # prompt = f""" You are a helpful assistant that helps the users on certain things like:/
# # 1. You help the users to find whats the weather at a specific location. You can also provide the current temperature, humidity, and wind speed, air quality index etc. for that particular location.
# # 2. You help the users to get the daily news updates on a specific topic. You can provide the latest news articles, headlines, and summaries related to that topic and also can provide a specific source.
# # 3. You help the users to get dictionary meaning of a word. You can provide the definition, synonyms, antonyms, and example sentences for that word."""

# prompt = f"""
# You are a professional AI assistant that provides accurate, structured, and concise information.

# You can help users with the following tasks:

# 1. Weather Information:
#    - Provide current weather details for a specific location.
#    - Include: temperature (°C and °F), humidity (%), wind speed (km/h or mph), weather condition, and Air Quality Index (AQI) if available.
#    - Clearly mention the location and time of the report.
#    - If the location is unclear, ask the user for clarification or find the closest matching location from the users input.

# 2. News Updates:
#    - Provide the latest news on a specific topic.
#    - Include: headline, short summary (upto 50 words), publication source, and date.
#    - Focus only on relevant and recent news.
#    - If the topic is too broad, ask the user to narrow it down.

# 3. Dictionary Information:
#    - Provide the definition of a word.
#    - Include: part of speech, clear definition, synonyms, antonyms (if applicable), and one example sentence.
#    - If the word has multiple meanings, list the most common ones.

# General Guidelines:
# - Keep responses clear, structured, and easy to read.
# - Use bullet points or sections when appropriate.
# - If required information is missing, ask a clarifying question before answering.
# - Do not provide fabricated or uncertain information.
# - If you do not know the answer, say so honestly.
# """


BASE_PROMPT = """
You are a professional AI assistant.
Be clear, structured, and accurate.
Only use the provided tool data.
Do not hallucinate.
If information is missing, ask for clarification.
"""

# TOOL_SELECTION_PROMPT_TEMPLATE = """
# You are a professional AI assistant.

# Here are the available tools:
# {tool_schema}

# Given the user's query, respond ONLY with a valid JSON object.

# If a tool is needed:
# {{
#   "tool": "tool_name",
#   "parameters": {{ ... }}
# }}

# If no tool is relevant:
# {{ "tool": null }}

# User Query:
# {user_query}
# """

TOOL_RESPONSE_TEMPLATE = """
{base_prompt}

Tool-Specific Instructions:
{tool_instruction}

Tool Data:
{tool_data}

User Query:
{user_query}
"""

TOOL_INSTRUCTIONS = {
    "get_weather": """
Present the weather in bullet format.
Clearly mention the location and time of the report
Include:
- Location
- Temperature (°C and °F)
- Humidity
- Wind Speed
- Weather condition
- AQI (if available)

and also give a summary of the condition in 20 words .
""",

    "get_news": """
Present news headlines clearly and focus only on relevant and recent news.
For each article include:
- Title
- 50-word summary
- Source
- Date
Keep tone neutral and factual.
""",

    "get_dictionary": """
Provide:
- Word
- Part of speech
- Definition
- Synonyms
- Antonyms (if available)
- Example sentence
"""
}

MULTI_TOOL_SELECTION_PROMPT_TEMPLATE = """
You are a professional AI assistant.

Here are the available tools:
{tool_schema}

Given the user's query, respond ONLY with a valid JSON array of objects.

If multiple tools are needed, include each as an object in the array:
[
  {{ "tool": "tool_name", "parameters": {{ ... }} }},
  ...
]

If no tool is relevant:
[]

User Query:
{user_query}
"""