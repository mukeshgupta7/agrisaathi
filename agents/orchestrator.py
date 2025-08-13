from agents.weather_agent import WeatherAgent
from agents.crop_agent import CropAgent
from agents.market_agent import MarketAgent
from agents.finance_agent import FinanceAgent
from agents.policy_agent import PolicyAgent

class MultiAgentOrchestrator:
    """
    Routes detected intent to the appropriate specialized agent.
    """
    def __init__(self):
        self.agents = {
            "weather": WeatherAgent(),
            "crop": CropAgent(),
            "market": MarketAgent(),
            "finance": FinanceAgent(),
            "policy": PolicyAgent(),
            "general": CropAgent()  # default fallback
        }

    async def handle_query(self, intent, entities, location):
        agent = self.agents.get(intent, self.agents["general"])
        return await agent.handle(intent, entities, location)
