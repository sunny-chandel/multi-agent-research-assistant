"""
Document Analysis Agent - Analyzes documents and extracts insights
"""

from typing import List, Dict, Optional

from langchain_openai import ChatOpenAI

from .base_agent import BaseAgent
from ..state import SearchResult, DocumentChunk


class DocumentAgent(BaseAgent):
    """
    Agent specialized in document analysis and insight extraction.

    Processes documents, search results, and other text sources
    to extract key information and insights.
    """

    def __init__(self, llm: ChatOpenAI):
        super().__init__(
            llm=llm,
            name="Document Agent",
            description="Analyzes documents and extracts key insights"
        )
        self.documents: List[str] = []

    def execute(self, task: str, context: Optional[Dict] = None) -> List[str]:
        """Execute document analysis task"""
        search_results = context.get("search_results", []) if context else []
        return self.analyze(task, search_results)

    def analyze(
        self,
        query: str,
        search_results: List[SearchResult]
    ) -> List[str]:
        """
        Analyze search results and extract key insights.

        Args:
            query: The research query
            search_results: List of search results to analyze

        Returns:
            List of key insights extracted from the documents
        """
        # Combine all content
        contents = []
        for result in search_results:
            contents.append(f"Source: {result.title}\n{result.content}")

        combined_content = "\n\n---\n\n".join(contents)

        # Extract insights using LLM
        insights = self._extract_insights(query, combined_content)

        # Store in memory
        self.add_to_memory({
            "query": query,
            "source_count": len(search_results),
            "insight_count": len(insights)
        })

        return insights

    def _extract_insights(
        self,
        query: str,
        content: str
    ) -> List[str]:
        """
        Extract key insights from content using LLM.

        Args:
            query: The research query
            content: Combined content to analyze

        Returns:
            List of key insights
        """
        prompt = f"""You are a research analyst. Analyze the following content and extract
key insights relevant to the research query.

Research Query: {query}

Content:
{content[:8000]}  # Limit content length

Extract 5-7 key insights as a numbered list. Each insight should be:
- Specific and factual
- Relevant to the query
- Concise (1-2 sentences)

Key Insights:"""

        response = self._call_llm(prompt)

        # Parse insights from response
        insights = []
        for line in response.split("\n"):
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith("-")):
                # Remove numbering and bullets
                insight = line.lstrip("0123456789.-) ").strip()
                if insight:
                    insights.append(insight)

        return insights

    def add_documents(self, documents: List[str]):
        """Add documents to the agent's document store"""
        self.documents.extend(documents)

    def clear_documents(self):
        """Clear the document store"""
        self.documents = []

    def analyze_document(self, document: str, query: str) -> List[str]:
        """
        Analyze a single document.

        Args:
            document: Document content
            query: Research query

        Returns:
            List of insights from the document
        """
        prompt = f"""Analyze this document and extract key information relevant to: {query}

Document:
{document[:6000]}

Extract key points as a bullet list:"""

        response = self._call_llm(prompt)

        insights = []
        for line in response.split("\n"):
            line = line.strip()
            if line.startswith("-") or line.startswith("•"):
                insights.append(line.lstrip("-• ").strip())

        return insights
