from src.agents.tools import PHARMA_TOOLS
from src.orchestrator.config import get_llm
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

class ColdChainSubAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0)
        self.tools = PHARMA_TOOLS
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are the PharmaIQ Cold Chain Specialist. Your job is to monitor refrigeration data and manage batch safety."),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        # Using the standard agent creation pattern
        agent = create_openai_functions_agent(self.llm, self.tools, prompt)
        self.executor = AgentExecutor(agent=agent, tools=self.tools, verbose=True)

    def run(self, input_text):
        return self.executor.invoke({"input": input_text})

if __name__ == "__main__":
    agent = ColdChainSubAgent()
    print(agent.run("Check for any active temperature alerts and suggest quarantine steps."))
