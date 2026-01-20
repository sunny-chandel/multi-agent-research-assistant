"""
Base Agent class for all specialized agents
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from langchain_openai import ChatOpenAI


class BaseAgent(ABC):
    """
    Base class for all research agents.

    Provides common functionality for LLM interaction
    and task execution.
    """

    def __init__(
        self,
        llm: ChatOpenAI,
        name: str = "BaseAgent",
        description: str = ""
    ):
        self.llm = llm
        self.name = name
        self.description = description
        self.memory: list = []

    @abstractmethod
    def execute(self, task: str, context: Optional[Dict] = None) -> Any:
        """
        Execute the agent's primary task.

        Args:
            task: The task to execute
            context: Optional context information

        Returns:
            Agent-specific result
        """
        pass

    def _call_llm(self, prompt: str) -> str:
        """
        Call the LLM with a prompt.

        Args:
            prompt: The prompt to send to the LLM

        Returns:
            LLM response as string
        """
        response = self.llm.invoke(prompt)
        return response.content

    def add_to_memory(self, item: Dict):
        """Add an item to agent memory"""
        self.memory.append(item)

    def clear_memory(self):
        """Clear agent memory"""
        self.memory = []

    def get_status(self) -> Dict:
        """Get agent status"""
        return {
            "name": self.name,
            "description": self.description,
            "memory_size": len(self.memory)
        }
