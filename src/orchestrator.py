"""
Research Orchestrator - Main coordinator for multi-agent research
"""

import os
from typing import Optional, List, Dict

from langchain_openai import ChatOpenAI

from .state import ResearchState, ResearchResult, create_initial_state
from .graph import create_research_graph
from .agents.web_search_agent import WebSearchAgent
from .agents.document_agent import DocumentAgent
from .agents.summarizer_agent import SummarizerAgent


class ResearchOrchestrator:
    """
    Orchestrates multi-agent research workflow.

    Coordinates between:
    - Web Search Agent: Finds relevant information online
    - Document Agent: Analyzes documents and extracts insights
    - Summarizer Agent: Synthesizes findings into reports
    """

    def __init__(
        self,
        model_name: str = "gpt-4",
        temperature: float = 0.7,
        max_search_results: int = 5,
        verbose: bool = False
    ):
        self.model_name = model_name
        self.temperature = temperature
        self.max_search_results = max_search_results
        self.verbose = verbose

        self._init_components()

    def _init_components(self):
        """Initialize LLM and agents"""
        # Initialize LLM
        self.llm = ChatOpenAI(
            model=self.model_name,
            temperature=self.temperature,
            api_key=os.getenv("OPENAI_API_KEY")
        )

        # Initialize agents
        self.web_search_agent = WebSearchAgent(
            llm=self.llm,
            max_results=self.max_search_results
        )

        self.document_agent = DocumentAgent(
            llm=self.llm
        )

        self.summarizer_agent = SummarizerAgent(
            llm=self.llm
        )

        # Create the research graph
        self.graph = create_research_graph(
            web_search_agent=self.web_search_agent,
            document_agent=self.document_agent,
            summarizer_agent=self.summarizer_agent
        )

    def research(self, query: str) -> ResearchResult:
        """
        Execute a research task.

        Args:
            query: The research question or topic

        Returns:
            ResearchResult with summary, findings, and sources
        """
        # Create initial state
        initial_state = create_initial_state(query)

        # Run the graph
        final_state = self.graph.invoke(initial_state)

        # Extract sources from search results
        sources = []
        for result in final_state.get("search_results", []):
            sources.append({
                "title": result.title,
                "url": result.url
            })

        # Build result
        return ResearchResult(
            summary=final_state.get("summary", ""),
            key_findings=final_state.get("key_findings", []),
            sources=sources,
            raw_data={
                "search_results": final_state.get("search_results", []),
                "document_insights": final_state.get("document_insights", []),
                "agent_messages": final_state.get("agent_messages", [])
            }
        )

    def research_with_documents(
        self,
        query: str,
        documents: List[str]
    ) -> ResearchResult:
        """
        Execute research with additional document context.

        Args:
            query: The research question
            documents: List of document contents to analyze

        Returns:
            ResearchResult with summary, findings, and sources
        """
        # Add documents to the document agent
        self.document_agent.add_documents(documents)

        # Run standard research
        return self.research(query)

    def get_agent_status(self) -> Dict:
        """Get the status of all agents"""
        return {
            "web_search_agent": "ready",
            "document_agent": "ready",
            "summarizer_agent": "ready"
        }
