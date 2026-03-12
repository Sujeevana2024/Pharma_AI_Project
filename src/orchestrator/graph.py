from typing import TypedDict, List, Annotated
from langgraph.graph import StateGraph, END
import operator
from src.orchestrator.planner import PlannerAgent
from src.orchestrator.orchestrator import OrchestratorAgent
from src.orchestrator.critic import CriticAgent
from src.agents.cold_chain_agent import ColdChainSubAgent
from src.agents.forecasting_agent import ForecastingSubAgent
from src.agents.inventory_agent import InventorySubAgent
from src.agents.scheduling_agent import StaffSchedulingSubAgent
from src.gateway.gateway import QualityGateway
from src.execution.execution import ExecutionPlatform

class PharmaState(TypedDict):
    plans: Annotated[List[str], operator.add]
    actions: Annotated[List[dict], operator.add]
    critiques: Annotated[List[str], operator.add]
    status: str
    raw_data: dict
    errors: Annotated[List[str], operator.add]

# Instantiate Components
_planner = PlannerAgent()
_orchestrator = OrchestratorAgent()
_critic = CriticAgent()
_cold_chain = ColdChainSubAgent()
_forecasting = ForecastingSubAgent()
_gateway = QualityGateway()
_executor = ExecutionPlatform()

def planner_node(state):
    return _planner.run(state)

def orchestrator_node(state):
    # This node could also branch out to sub-agents if needed.
    # For now, we'll keep it as the action generator.
    return _orchestrator.run(state)

def critic_node(state):
    return _critic.run(state)

def gateway_node(state):
    actions = state.get("actions", [])
    critiques = state.get("critiques", [])
    status = _gateway.triage(actions, critiques)
    
    # If escalated, preserve the 'behind-the-scenes' data for the HITL manager
    raw_data = {}
    if status == "escalated":
        raw_data = {
            "proposed_actions": actions,
            "safety_critiques": critiques,
            "reason": "High risk or financial commitment detected."
        }
    
    # If approved, run automation
    if status == "approved":
        for action in actions:
            if action.get("type") == "alert":
                _executor.send_alert(action.get("content"))
            
    return {"status": status, "raw_data": raw_data}

def create_pharma_graph():
    workflow = StateGraph(PharmaState)

    workflow.add_node("planner", planner_node)
    workflow.add_node("orchestrator", orchestrator_node)
    workflow.add_node("critic", critic_node)
    workflow.add_node("gateway", gateway_node)

    workflow.set_entry_point("planner")
    workflow.add_edge("planner", "orchestrator")
    workflow.add_edge("orchestrator", "critic")
    workflow.add_edge("critic", "gateway")
    workflow.add_edge("gateway", END)

    return workflow.compile()

if __name__ == "__main__":
    app = create_pharma_graph()
    initial_state = {
        "plans": [],
        "actions": [],
        "critiques": [],
        "status": "pending",
        "raw_data": {},
        "errors": []
    }
    for output in app.stream(initial_state):
        print(output)
