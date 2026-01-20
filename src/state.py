"""
State management for the multi-agent system
"""

from typing import List, Dict, Optional, TypedDict, Annotated
from dataclasses import dataclass, field
from pydantic import BaseModel
import operator


class AgentMessage(BaseModel):
    """Message from an agent"""
    agent_name: str
    content: str
    metadata: Dict = {}


class SearchResult(BaseModel):
    """A web search result"""
    title: str
    url: str
    content: str
    score: float = 0.0


class DocumentChunk(BaseModel):
    """A chunk from a document"""
    text: str
    source: str
    page: int = 0


@dataclass
class ResearchResult:
    """Final research result"""
    summary: str
    key_findings: List[str] = field(default_factory=list)
    sources: List[Dict] = field(default_factory=list)
    raw_data: Dict = field(default_factory=dict)


class ResearchState(TypedDict):
    """State for the research workflow"""
    # Input
    query: str

    # Agent outputs
    search_results: Annotated[List[SearchResult], operator.add]
    document_insights: Annotated[List[str], operator.add]
    agent_messages: Annotated[List[AgentMessage], operator.add]

    # Processing state
    current_agent: str
    iteration: int

    # Output
    summary: str
    key_findings: List[str]
    final_report: str


def create_initial_state(query: str) -> ResearchState:
    """Create the initial state for a research task"""
    return {
        "query": query,
        "search_results": [],
        "document_insights": [],
        "agent_messages": [],
        "current_agent": "coordinator",
        "iteration": 0,
        "summary": "",
        "key_findings": [],
        "final_report": ""
    }
