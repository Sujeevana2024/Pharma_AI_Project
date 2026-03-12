from src.orchestrator.config import get_llm
from langchain_core.messages import HumanMessage, SystemMessage

class CriticAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0.1)

    def run(self, state):
        print("--- RUNNING CRITIC AGENT ---")
        actions = state.get("actions", [])
        
        system_msg = SystemMessage(content="""
        You are the PharmaIQ Critic Agent (The Safety Officer). 
        Your job is to scrutinize proposed actions for:
        1. Medical safety risks.
        2. Regulatory compliance (Schedule H).
        3. Operational risks.
        
        If you find a risk, explicitly state it in your critique.
        """)
        
        prompt = f"Evaluate the safety and compliance of these actions: {actions}"
        result = self.llm.invoke([system_msg, HumanMessage(content=prompt)])
        
        return {
            "critiques": [result.content],
            "current_agent": "gateway"
        }

if __name__ == "__main__":
    critic = CriticAgent()
    print(critic.run({"actions": [{"type": "alert", "content": "Quarantine BATCH-102"}]}))
