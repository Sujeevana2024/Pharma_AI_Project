from src.orchestrator.config import get_llm
from src.agents.tools import PHARMA_TOOLS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage
import json

class PlannerAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0.1)
        # We bind tools so the planner can query databases during reasoning
        self.llm_with_tools = self.llm.bind_tools(PHARMA_TOOLS)

    def run(self, state):
        print("--- RUNNING PLANNER AGENT ---")
        
        system_msg = SystemMessage(content="""
        You are the PharmaIQ Planner Agent. Your goal is to look at all available data 
        (Cold Chain, Epidemiological, Inventory, and HR) to identify issues and correlations.
        
        Priorities:
        1. Safety (Cold Chain alerts)
        2. Compliance (Staffing/Schedule H)
        3. Operational efficiency (Inventory spikes vs disease trends)
        
        Generate a prioritized list of plans.
        """)
        
        # In a real LangGraph flow, this would be a loop of tool calls.
        # For this step, we'll demonstrate a single reasoning pass using the tools.
        
        # Mocking a call to get current state (usually tools would be called here)
        # To keep it simple for the first node implementation:
        prompt = "Analyze the current state of all pharmacy datasets and suggest a prioritized plan."
        
        # For now, let's just use the LLM to generate the plan string
        result = self.llm.invoke([system_msg, HumanMessage(content=prompt)])
        
        return {
            "plans": [result.content],
            "current_agent": "orchestrator"
        }

if __name__ == "__main__":
    planner = PlannerAgent()
    print(planner.run({}))
