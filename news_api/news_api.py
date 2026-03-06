"""
Defines utilities to fetch news articles for a topic via NewsAPI and format them.
"""

import requests
import os

def get_news_by_topic(topic):
    api_key = os.getenv('NEWS_API_KEY')  # Replace with your actual news API key
    base_url = 'https://newsapi.org/v2/everything'
    params = {
        'q': topic,
        'apiKey': api_key,
        'pageSize': 5,
        'sortBy': 'publishedAt',
        'language': 'en'
    }
    response = requests.get(base_url, params=params)
    response.raise_for_status()
    return response.json()

def format_news_data(news_json):
    articles = news_json.get('articles', [])
    formatted = []

    for article in articles:
        headline = article.get('title') or "No title"
        summary = article.get('description') or "No summary available."
        source = article.get('source', {}).get('name') or "Unknown source"
        date = article.get('publishedAt') or "Unknown date"

        formatted.append(
            f"Headline: {headline}\n"
            f"Summary: {summary}\n"
            f"Source: {source}\n"
            f"Date: {date}"
        )

    return "\n\n".join(formatted)