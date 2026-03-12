from src.orchestrator.graph import create_pharma_graph

def run_simulation(scenario_name, initial_raw_data=None):
    print(f"\n{'='*20} {scenario_name} {'='*20}")
    app = create_pharma_graph()
    
    state = {
        "plans": [],
        "actions": [],
        "critiques": [],
        "status": "pending",
        "raw_data": initial_raw_data or {},
        "errors": []
    }
    
    for output in app.stream(state):
        # We only print the latest updates for clarity
        node_name = list(output.keys())[0]
        data = output[node_name]
        print(f"NODE: {node_name}")
        if 'status' in data:
            print(f"FINAL STATUS: {data['status']}")
        if data.get('raw_data'):
            print(f"HITL RAW DATA: {data['raw_data']}")

if __name__ == "__main__":
    # Test Scenario 1: Normal Operation (Alert)
    # Planner will suggest checking things, Orch will generate alert, Gateway will approve.
    run_simulation("SCENARIO 1: Automated Alerting")
