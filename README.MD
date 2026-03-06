# Groq AI Assistant Bot

This repository contains a Streamlit-based chatbot application that leverages the Groq AI client and several external APIs to provide weather information, news updates, and dictionary definitions. The app routes user queries through a tool system and returns formatted data to users via a conversational interface.

##  Features

- **Weather Lookup**: Retrieve current weather details for any city (temperature, humidity, wind speed, condition, etc.).
- **News Fetching**: Get the latest news articles on a chosen topic with summaries.
- **Dictionary Definitions**: Look up word meanings, parts of speech, synonyms, antonyms, and examples.
- **Tool Router**: Modular architecture allows adding new tools easily.
- **Streamlit UI**: Intuitive chat-style interface with session state support.

## Repository Structure

```
app.py                   # Streamlit entrypoint
Dockerfile               # Container build configuration
requirements.txt         # Python dependencies
prompts.py               # Chatbot prompt templates
groq_client.py           # Groq API wrapper
schemas.py               # Pydantic models for tool calls

weather_api/             # Weather-related utilities
    __init__.py
    weather_api.py
news_api/                # News API utilities
    __init__.py
    news_api.py
dictionary_api/          # Dictionary API utilities
    __init__.py
    dictionary_api.py

services/                # Internal routing logic
    tool_router.py

tests/                   # (Empty) placeholder for future tests

```

##  Getting Started

### Prerequisites

- Docker (for containerized deployment)
- Python 3.11+ (if running locally)
- API keys stored in a `.env` file:
  ```text
  GROQ_API_KEY="your_groq_key"
  OPENWEATHER_API_KEY="your_openweather_key"
  NEWS_API_KEY="your_news_api_key"
  DICTIONARY_API_KEY="your_dictionary_api_key"
  ```

### Running Locally

1. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS/Linux
   .\\venv\\Scripts\\activate # Windows PowerShell
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and set your API keys.
4. Start the Streamlit app:
   ```bash
   streamlit run app.py
   ```
5. Open `http://localhost:8501` in your browser.

### Docker Deployment

Build the container:
```bash
docker build -t groq-bot .
```

Run it locally:
```bash
docker run -p 8501:8501 --env-file .env groq-bot
```

##  How It Works

1. **User Interaction**: A user types in a query through the Streamlit chat interface.
2. **Tool Selection**: The app determines which tool(s) are needed based on the query.
3. **API Calls**: Selected tool functions call external APIs (OpenWeather, NewsAPI, Dictionary API).
4. **Formatting**: Raw JSON responses are formatted into human-readable text.
5. **Groq Chat**: The formatted output is combined with prompts and sent to the Groq AI model for final response.

##  Adding New Tools

1. Create a new module under `services/` or a new API package.
2. Implement `get_<feature>` and `format_<feature>_data` functions.
3. Register the tool in `services/tool_router.py` under `ALLOWED_TOOLS`.
4. Update prompts in `prompts.py` if the tool requires guidance.

##  Testing

Currently, no tests are defined. Add unit tests under the `tests/` directory using `pytest` or another testing framework.

##  Notes

- The project uses environment variables for API keys. Ensure these are kept secure and not checked into source control.
- The Groq API wrapper assumes a streamable chat completion model; adjust parameters as needed.

##  License

This project is provided under the MIT License. Feel free to adapt or extend it.

---

Happy building! Let me know if you need help enhancing the README or adding documentation.