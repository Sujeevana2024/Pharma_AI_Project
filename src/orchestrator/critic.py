from src.orchestrator.config import get_llm
from src.orchestrator.prompts import CRITIC_SYSTEM_PROMPT

class CriticAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0.1)

    def run(self, state):
        print("--- RUNNING CRITIC AGENT ---")
        actions = state.get("actions", [])
        
        system_msg = SystemMessage(content=CRITIC_SYSTEM_PROMPT)
        
        prompt = f"Evaluate the safety and compliance of these actions: {actions}"
        result = self.llm.invoke([system_msg, HumanMessage(content=prompt)])
        
        return {
            "critiques": [result.content],
            "current_agent": "gateway"
        }

if __name__ == "__main__":
    critic = CriticAgent()
    print(critic.run({"actions": [{"type": "alert", "content": "Quarantine BATCH-102"}]}))
