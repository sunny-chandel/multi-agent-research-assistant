"""
Web Search Agent - Searches the web for relevant information
"""

import os
from typing import List, Dict, Optional

from langchain_openai import ChatOpenAI

from .base_agent import BaseAgent
from ..state import SearchResult
from ..tools.web_search import TavilySearchTool


class WebSearchAgent(BaseAgent):
    """
    Agent specialized in web search and information retrieval.

    Uses Tavily API to search the web and extract relevant
    information for research queries.
    """

    def __init__(
        self,
        llm: ChatOpenAI,
        max_results: int = 5
    ):
        super().__init__(
            llm=llm,
            name="Web Search Agent",
            description="Searches the web for relevant information"
        )
        self.max_results = max_results
        self.search_tool = TavilySearchTool(max_results=max_results)

    def execute(self, task: str, context: Optional[Dict] = None) -> List[SearchResult]:
        """Execute web search task"""
        return self.search(task)

    def search(self, query: str) -> List[SearchResult]:
        """
        Search the web for information related to the query.

        Args:
            query: The search query

        Returns:
            List of SearchResult objects
        """
        # Enhance query using LLM
        enhanced_query = self._enhance_query(query)

        # Perform search
        raw_results = self.search_tool.search(enhanced_query)

        # Process and score results
        results = []
        for result in raw_results:
            search_result = SearchResult(
                title=result.get("title", ""),
                url=result.get("url", ""),
                content=result.get("content", ""),
                score=result.get("score", 0.0)
            )
            results.append(search_result)

        # Store in memory
        self.add_to_memory({
            "query": query,
            "enhanced_query": enhanced_query,
            "result_count": len(results)
        })

        return results

    def _enhance_query(self, query: str) -> str:
        """
        Use LLM to enhance the search query.

        Args:
            query: Original query

        Returns:
            Enhanced query for better search results
        """
        prompt = f"""You are a research assistant. Given the following research query,
generate an optimized search query that will find the most relevant and recent information.

Original query: {query}

Generate a concise, focused search query (no more than 10 words):"""

        enhanced = self._call_llm(prompt)
        return enhanced.strip()

    def filter_results(
        self,
        results: List[SearchResult],
        min_score: float = 0.5
    ) -> List[SearchResult]:
        """Filter results by minimum score"""
        return [r for r in results if r.score >= min_score]
