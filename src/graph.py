"""
LangGraph workflow definition for multi-agent research
"""

from typing import Literal
from langgraph.graph import StateGraph, END

from .state import ResearchState, AgentMessage
from .agents.web_search_agent import WebSearchAgent
from .agents.document_agent import DocumentAgent
from .agents.summarizer_agent import SummarizerAgent


def create_research_graph(
    web_search_agent: WebSearchAgent,
    document_agent: DocumentAgent,
    summarizer_agent: SummarizerAgent
) -> StateGraph:
    """
    Create the LangGraph workflow for research.

    The workflow:
    1. Coordinator routes to appropriate agents
    2. Web Search Agent gathers information from the web
    3. Document Agent analyzes any uploaded documents
    4. Summarizer Agent synthesizes all information
    """

    # Define the graph
    workflow = StateGraph(ResearchState)

    # Add nodes for each agent
    workflow.add_node("web_search", web_search_node(web_search_agent))
    workflow.add_node("document_analysis", document_node(document_agent))
    workflow.add_node("summarize", summarize_node(summarizer_agent))

    # Define edges
    workflow.set_entry_point("web_search")
    workflow.add_edge("web_search", "document_analysis")
    workflow.add_edge("document_analysis", "summarize")
    workflow.add_edge("summarize", END)

    return workflow.compile()


def web_search_node(agent: WebSearchAgent):
    """Node function for web search agent"""
    def node(state: ResearchState) -> ResearchState:
        query = state["query"]

        # Perform web search
        results = agent.search(query)

        # Create agent message
        message = AgentMessage(
            agent_name="Web Search Agent",
            content=f"Found {len(results)} relevant sources",
            metadata={"result_count": len(results)}
        )

        return {
            **state,
            "search_results": results,
            "agent_messages": state["agent_messages"] + [message],
            "current_agent": "web_search",
            "iteration": state["iteration"] + 1
        }

    return node


def document_node(agent: DocumentAgent):
    """Node function for document analysis agent"""
    def node(state: ResearchState) -> ResearchState:
        query = state["query"]
        search_results = state["search_results"]

        # Analyze search results as documents
        insights = agent.analyze(query, search_results)

        # Create agent message
        message = AgentMessage(
            agent_name="Document Agent",
            content=f"Extracted {len(insights)} key insights",
            metadata={"insight_count": len(insights)}
        )

        return {
            **state,
            "document_insights": insights,
            "agent_messages": state["agent_messages"] + [message],
            "current_agent": "document_analysis",
            "iteration": state["iteration"] + 1
        }

    return node


def summarize_node(agent: SummarizerAgent):
    """Node function for summarization agent"""
    def node(state: ResearchState) -> ResearchState:
        query = state["query"]
        search_results = state["search_results"]
        insights = state["document_insights"]

        # Create final summary
        summary, key_findings = agent.summarize(
            query=query,
            search_results=search_results,
            insights=insights
        )

        # Create agent message
        message = AgentMessage(
            agent_name="Summarizer Agent",
            content="Generated final research report",
            metadata={"finding_count": len(key_findings)}
        )

        return {
            **state,
            "summary": summary,
            "key_findings": key_findings,
            "final_report": summary,
            "agent_messages": state["agent_messages"] + [message],
            "current_agent": "summarizer",
            "iteration": state["iteration"] + 1
        }

    return node
