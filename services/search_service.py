"""
Search Service
=============
This module handles web search functionality using the Serper API.
It allows the bot to fetch real-time information when requested by the LLM.
"""

import requests
import json
from config.settings import settings
from utils.logger import get_logger

logger = get_logger(__name__)

def web_search(query: str) -> str:
    """
    Search the web using Serper API.
    
    Args:
        query (str): The search query string.
        
    Returns:
        str: A formatted string containing search results (titles, snippets, links).
             Returns error messages if the search fails.
    """
    try:
        logger.info(f"Searching web for: {query}")
        url = "https://google.serper.dev/search"
        payload = json.dumps({
            "q": query,
            "num": 5
        })
        headers = {
            'X-API-KEY': settings.SERPER_API_KEY,
            'Content-Type': 'application/json'
        }
        
        response = requests.post(url, headers=headers, data=payload)
        
        if response.status_code == 401:
            logger.critical("Serper Search Failed: 401 Unauthorized. Check SERPER_API_KEY.")
            return "Sorry, I cannot search the web right now due to a configuration error."
            
        response.raise_for_status()
        
        results = response.json().get('organic', [])
        return format_results(results)
        
    except Exception as e:
        logger.error(f"Web search failed: {e}")
        return "Sorry, I couldn't perform the web search at this time."

def format_results(results: list) -> str:
    """Format search results into a readable string."""
    if not results:
        return "No results found."
        
    formatted = []
    for item in results:
        title = item.get('title', 'No Title')
        snippet = item.get('snippet', 'No Snippet')
        link = item.get('link', 'No Link')
        formatted.append(f"Title: {title}\nSnippet: {snippet}\nLink: {link}\n")
    
    return "\n---\n".join(formatted)
