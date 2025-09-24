from typing import Dict, Any

class FarmerOrg:
    def __init__(self, org_id: str, fabric_simulator):
        self.org_id = org_id
        self.fabric = fabric_simulator
        self.role = "farmer"
    
    def register_herb(self, herb_id: str, herb_name: str, quantity: float, harvest_date: str) -> Dict:
        """Register a new herb batch"""
        args = {
            "herb_id": herb_id,
            "herb_name": herb_name,
            "quantity": quantity,
            "harvest_date": harvest_date
        }
        
        return self.fabric.submit_transaction(self.org_id, "register_herb", args)
    
    def transfer_to_collector(self, herb_id: str, collector_org_id: str) -> Dict:
        """Transfer herb to collector organization"""
        args = {
            "herb_id": herb_id,
            "new_owner": collector_org_id
        }
        
        return self.fabric.submit_transaction(self.org_id, "transfer_herb", args)
    
    def view_herb_history(self, herb_id: str) -> Dict:
        """View herb history"""
        return self.fabric.query_chaincode("get_herb_history", {"herb_id": herb_id})