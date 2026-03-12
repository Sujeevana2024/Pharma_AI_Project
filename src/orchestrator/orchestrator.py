from src.orchestrator.config import get_llm
from langchain_core.messages import HumanMessage, SystemMessage

class OrchestratorAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0)

    def run(self, state):
        print("--- RUNNING ORCHESTRATOR AGENT ---")
        plans = state.get("plans", [])
        
        system_msg = SystemMessage(content="""
        You are the PharmaIQ Orchestrator. You take high-level plans and 
        break them down into specific executable ACTIONS for sub-agents or Execution Platforms.
        
        Format each action as a dictionary with 'type', 'domain', and 'action_details'.
        """)
        
        prompt = f"Convert these plans into specific actions: {plans}"
        result = self.llm.invoke([system_msg, HumanMessage(content=prompt)])
        
        # In a production version, we'd parse JSON here.
        # Demonstrating the flow:
        return {
            "actions": [{"type": "summary", "content": result.content}],
            "current_agent": "critic"
        }

if __name__ == "__main__":
    orch = OrchestratorAgent()
    print(orch.run({"plans": ["Stock up on Paracetamol due to Dengue spike."]}))
