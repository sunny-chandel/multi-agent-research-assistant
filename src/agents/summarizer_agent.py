"""
Summarizer Agent - Synthesizes research findings into reports
"""

from typing import List, Dict, Optional, Tuple

from langchain_openai import ChatOpenAI

from .base_agent import BaseAgent
from ..state import SearchResult


class SummarizerAgent(BaseAgent):
    """
    Agent specialized in summarization and report generation.

    Takes information from multiple sources and creates
    coherent, comprehensive research summaries.
    """

    def __init__(self, llm: ChatOpenAI):
        super().__init__(
            llm=llm,
            name="Summarizer Agent",
            description="Synthesizes findings into comprehensive reports"
        )

    def execute(self, task: str, context: Optional[Dict] = None) -> Tuple[str, List[str]]:
        """Execute summarization task"""
        search_results = context.get("search_results", []) if context else []
        insights = context.get("insights", []) if context else []
        return self.summarize(task, search_results, insights)

    def summarize(
        self,
        query: str,
        search_results: List[SearchResult],
        insights: List[str]
    ) -> Tuple[str, List[str]]:
        """
        Create a comprehensive summary from all gathered information.

        Args:
            query: The original research query
            search_results: Web search results
            insights: Extracted insights from document analysis

        Returns:
            Tuple of (summary text, list of key findings)
        """
        # Prepare source information
        sources_text = ""
        for i, result in enumerate(search_results[:5], 1):
            sources_text += f"\nSource {i}: {result.title}\n{result.content[:500]}\n"

        # Prepare insights
        insights_text = "\n".join([f"- {insight}" for insight in insights])

        # Generate summary
        summary = self._generate_summary(query, sources_text, insights_text)

        # Extract key findings
        key_findings = self._extract_key_findings(summary)

        # Store in memory
        self.add_to_memory({
            "query": query,
            "source_count": len(search_results),
            "insight_count": len(insights),
            "summary_length": len(summary)
        })

        return summary, key_findings

    def _generate_summary(
        self,
        query: str,
        sources: str,
        insights: str
    ) -> str:
        """Generate the main research summary"""
        prompt = f"""You are a research report writer. Create a comprehensive summary
for the following research query, using the provided sources and insights.

Research Query: {query}

Sources:
{sources}

Key Insights:
{insights}

Write a well-structured research summary that:
1. Directly addresses the research query
2. Synthesizes information from multiple sources
3. Presents findings in a clear, logical manner
4. Is approximately 200-300 words

Research Summary:"""

        return self._call_llm(prompt)

    def _extract_key_findings(self, summary: str) -> List[str]:
        """Extract key findings from the summary"""
        prompt = f"""From the following research summary, extract 3-5 key findings.
Each finding should be a single, concise statement.

Summary:
{summary}

Key Findings (as a numbered list):"""

        response = self._call_llm(prompt)

        findings = []
        for line in response.split("\n"):
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith("-")):
                finding = line.lstrip("0123456789.-) ").strip()
                if finding:
                    findings.append(finding)

        return findings[:5]  # Limit to 5 findings

    def generate_report(
        self,
        query: str,
        summary: str,
        key_findings: List[str],
        sources: List[Dict]
    ) -> str:
        """
        Generate a formatted research report.

        Args:
            query: Research query
            summary: Main summary text
            key_findings: List of key findings
            sources: List of source dictionaries

        Returns:
            Formatted report string
        """
        report = f"""# Research Report

## Query
{query}

## Summary
{summary}

## Key Findings
"""
        for i, finding in enumerate(key_findings, 1):
            report += f"{i}. {finding}\n"

        report += "\n## Sources\n"
        for source in sources:
            title = source.get("title", "Unknown")
            url = source.get("url", "")
            report += f"- [{title}]({url})\n"

        return report
