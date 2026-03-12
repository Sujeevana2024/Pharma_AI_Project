class ExecutionPlatform:
    def __init__(self):
        pass

    def send_alert(self, content):
        """Simulates sending a real-time alert (Email/SMS/Web)."""
        print(f"!!! [ALERT SYSTEM] Real Alert Sent: {content}")
        return True

    def place_simulated_order(self, details):
        """Simulates placing an order into the ERP system."""
        print(f">>> [ORDER SYSTEM] Simulated Order Placed: {details}")
        return True

if __name__ == "__main__":
    platform = ExecutionPlatform()
    platform.send_alert("Temperature failure in FRIDGE-002!")
    platform.place_simulated_order({"sku": "PARACETAMOL", "quantity": 100})
