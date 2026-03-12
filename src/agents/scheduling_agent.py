from src.agents.tools import PHARMA_TOOLS
from src.orchestrator.config import get_llm
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

class StaffSchedulingSubAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0)
        self.tools = PHARMA_TOOLS
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are the PharmaIQ Staff Scheduling Specialist. Analyze shifts for compliance gaps (Schedule H) and absenteeism."),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        agent = create_openai_functions_agent(self.llm, self.tools, prompt)
        self.executor = AgentExecutor(agent=agent, tools=self.tools, verbose=True)

    def run(self, input_text):
        return self.executor.invoke({"input": input_text})

if __name__ == "__main__":
    agent = StaffSchedulingSubAgent()
    print(agent.run("Review the current schedule for any compliance flags or missing pharmacists."))
