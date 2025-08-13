from abc import ABC, abstractmethod

class BaseAgent(ABC):
    """
    Base class for all agents. Each agent must implement handle()
    which processes (intent, entities, location) and returns a dict:
    {
        "answer": str,
        "explanation": str,
        "sources": list
    }
    """
    @abstractmethod
    async def handle(self, intent, entities, location):
        pass
