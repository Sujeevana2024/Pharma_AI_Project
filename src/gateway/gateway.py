from typing import Any

class QualityGateway:
    def __init__(self):
        pass

    def triage(self, actions: list, critiques: list) -> str:
        """
        Triages actions based on safety critiques and action types.
        Returns: 'approved', 'rejected', or 'escalated'
        """
        print("--- TRIAGING ACTIONS ---")
        
        # Rule 1: Escalation on Risk
        # If any critique mentions safety risks or danger, escalate to Layer 7.
        for critique in critiques:
            c_lower = critique.lower()
            if "risk" in c_lower or "danger" in c_lower or "safety" in c_lower:
                print("GATEWAY: High risk detected. Escalating to HITL.")
                return "escalated"
        
        # Rule 2: Escalation on Financial/Inventory Commitment
        # Per user request: All inventory reorder approvals go to layer 7.
        for action in actions:
            if action.get("type") == "order" or action.get("domain") == "inventory":
                print("GATEWAY: Inventory order detected. Escalating for approval.")
                return "escalated"
        
        # Rule 3: Rejection on Inconsistency
        # (Simplified) If there are no actions but plans existed, something went wrong.
        if not actions:
            return "rejected"
            
        print("GATEWAY: Actions approved for automated execution.")
        return "approved"

if __name__ == "__main__":
    gateway = QualityGateway()
    # Test Escalation
    print(gateway.triage([{"type": "order"}], ["Plan looks good."]))
    # Test Approval
    print(gateway.triage([{"type": "alert"}], ["Plan looks good."]))
