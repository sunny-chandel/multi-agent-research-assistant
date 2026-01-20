"""
Agent modules for multi-agent research system
"""

from .base_agent import BaseAgent
from .web_search_agent import WebSearchAgent
from .document_agent import DocumentAgent
from .summarizer_agent import SummarizerAgent

__all__ = [
    "BaseAgent",
    "WebSearchAgent",
    "DocumentAgent",
    "SummarizerAgent"
]
