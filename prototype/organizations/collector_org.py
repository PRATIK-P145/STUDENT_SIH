from typing import Dict, Any

class CollectorOrg:
    def __init__(self, org_id: str, fabric_simulator):
        self.org_id = org_id
        self.fabric = fabric_simulator
        self.role = "collector"
    
    def transfer_to_tester(self, herb_id: str, tester_org_id: str) -> Dict:
        """Transfer herb to tester organization"""
        args = {
            "herb_id": herb_id,
            "new_owner": tester_org_id
        }
        
        return self.fabric.submit_transaction(self.org_id, "transfer_herb", args)
    
    def request_testing(self, herb_id: str, test_type: str) -> Dict:
        """Request testing for a herb"""
        # In a real scenario, this would notify the tester org
        return {"message": f"Testing requested for {herb_id}, test type: {test_type}"}
    
    def view_herb_details(self, herb_id: str) -> Dict:
        """View herb details"""
        return self.fabric.query_chaincode("get_herb", {"herb_id": herb_id})