"""
Routes tool invocation requests to the appropriate API functions and handles formatting.
Maintains a registry of allowed tools and their formatters.
"""

from weather_api.weather_api import get_weather_by_city, format_weather_data
from news_api.news_api import get_news_by_topic, format_news_data
from dictionary_api.dictionary_api import get_definition_by_word, format_dictionary_data


ALLOWED_TOOLS = {
    "get_weather": {
        "function": get_weather_by_city,
        "formatter": format_weather_data
    },
    "get_news": {
        "function": get_news_by_topic,
        "formatter": format_news_data
    },
    "get_dictionary": {
        "function": get_definition_by_word,
        "formatter": format_dictionary_data
    }
}

def execute_tool(tool_name, parameters):
    if tool_name not in ALLOWED_TOOLS:
        raise ValueError("Invalid tool selected.")

    tool_entry = ALLOWED_TOOLS[tool_name]
    raw_data = tool_entry["function"](**parameters)
    formatted_data = tool_entry["formatter"](raw_data)
    return formatted_data


def execute_multiple_tools(tools_list):
    """
    Execute multiple tools sequentially.
    
    Args:
        tools_list: List of dicts with 'tool_name' and 'parameters' keys
    
    Returns:
        List of formatted results from each tool
    """
    results = []
    for tool_spec in tools_list:
        tool_name = tool_spec.get("tool_name")
        parameters = tool_spec.get("parameters", {})
        try:
            result = execute_tool(tool_name, parameters)
            results.append(result)
        except Exception as e:
            results.append({"error": str(e)})
    return results