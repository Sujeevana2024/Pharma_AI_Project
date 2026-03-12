from src.orchestrator.graph import create_pharma_graph

def run_simulation(scenario_name):
    print(f"\n{'='*20} {scenario_name} {'='*20}")
    app = create_pharma_graph()
    
    # We mock a state where the planner has already found an inventory issue
    state = {
        "plans": ["Inventory is low for Paracetamol. Suggesting a reorder of 100 units."],
        "actions": [{"type": "order", "domain": "inventory", "details": {"sku": "PARACETAMOL", "qty": 100}}],
        "critiques": ["Plan looks safe, but requires financial approval."],
        "status": "pending",
        "raw_data": {},
        "errors": []
    }
    
    # Run only the gateway node to see triaging
    final_output = app.invoke(state)
    print(f"FINAL STATUS: {final_output['status']}")
    print(f"HITL RAW DATA CAPTURED: {final_output['raw_data']}")

if __name__ == "__main__":
    run_simulation("SCENARIO 2: Inventory Reorder Escalation")
