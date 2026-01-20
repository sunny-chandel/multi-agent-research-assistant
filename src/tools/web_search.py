"""
Web Search Tool using Tavily API
"""

import os
from typing import List, Dict, Optional


class TavilySearchTool:
    """
    Web search tool using Tavily API.

    Tavily provides AI-optimized search results with
    relevant content extraction.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        max_results: int = 5,
        search_depth: str = "basic"
    ):
        self.api_key = api_key or os.getenv("TAVILY_API_KEY")
        self.max_results = max_results
        self.search_depth = search_depth

        if not self.api_key:
            print("Warning: TAVILY_API_KEY not set. Search will use mock data.")

        self._init_client()

    def _init_client(self):
        """Initialize the Tavily client"""
        try:
            from tavily import TavilyClient
            if self.api_key:
                self.client = TavilyClient(api_key=self.api_key)
            else:
                self.client = None
        except ImportError:
            print("Warning: tavily-python not installed")
            self.client = None

    def search(self, query: str) -> List[Dict]:
        """
        Search the web using Tavily API.

        Args:
            query: The search query

        Returns:
            List of search results with title, url, and content
        """
        if self.client is None:
            return self._mock_search(query)

        try:
            response = self.client.search(
                query=query,
                max_results=self.max_results,
                search_depth=self.search_depth
            )

            results = []
            for item in response.get("results", []):
                results.append({
                    "title": item.get("title", ""),
                    "url": item.get("url", ""),
                    "content": item.get("content", ""),
                    "score": item.get("score", 0.0)
                })

            return results

        except Exception as e:
            print(f"Search error: {e}")
            return self._mock_search(query)

    def _mock_search(self, query: str) -> List[Dict]:
        """Return mock search results for testing"""
        return [
            {
                "title": f"Research on {query}",
                "url": "https://example.com/article1",
                "content": f"This is sample content about {query}. "
                          f"It contains relevant information for research purposes.",
                "score": 0.95
            },
            {
                "title": f"Understanding {query}",
                "url": "https://example.com/article2",
                "content": f"A comprehensive overview of {query} and its implications. "
                          f"This article explores various aspects of the topic.",
                "score": 0.88
            },
            {
                "title": f"Latest Developments in {query}",
                "url": "https://example.com/article3",
                "content": f"Recent advancements and news related to {query}. "
                          f"Stay updated with the latest findings.",
                "score": 0.82
            }
        ]

    def search_with_context(
        self,
        query: str,
        context: str
    ) -> List[Dict]:
        """
        Search with additional context for better results.

        Args:
            query: The search query
            context: Additional context to refine search

        Returns:
            List of search results
        """
        enhanced_query = f"{query} {context}"
        return self.search(enhanced_query)
