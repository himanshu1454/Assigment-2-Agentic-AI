"""
tools.py - Research Tools for the Autonomous Research Agent

This module defines two LangChain tools:
1. Web Search Tool - Uses DuckDuckGo for live web search
2. Wikipedia Knowledge Tool - Uses Wikipedia for structured knowledge retrieval
"""

from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun


def get_search_tool():
    """
    Creates and returns a DuckDuckGo web search tool.
    No API key required — uses DuckDuckGo's public search API.
    """
    search = DuckDuckGoSearchRun()
    search.name = "web_search"
    search.description = (
        "Useful for searching the web for current and up-to-date information "
        "on any topic. Input should be a search query string."
    )
    return search


def get_wikipedia_tool():
    """
    Creates and returns a Wikipedia knowledge tool.
    Fetches summaries and structured content from Wikipedia articles.
    """
    api_wrapper = WikipediaAPIWrapper(
        top_k_results=3,
        doc_content_chars_max=4000
    )
    wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)
    wiki_tool.name = "wikipedia"
    wiki_tool.description = (
        "Useful for looking up detailed, structured background information "
        "on a topic from Wikipedia. Input should be a topic or keyword."
    )
    return wiki_tool


def get_all_tools():
    """Returns a list of all available research tools."""
    return [get_search_tool(), get_wikipedia_tool()]
