from typing import Dict, Any, List

class AyurvedicChaincode:
    def __init__(self):
        self.herb_records = {}
        self.test_results = {}
        self.supply_chain = {}
    
    def invoke(self, function: str, args: Dict, creator: str) -> Dict:
        """Invoke chaincode functions"""
        if function == "register_herb":
            return self.register_herb(args, creator)
        elif function == "transfer_herb":
            return self.transfer_herb(args, creator)
        elif function == "test_herb":
            return self.test_herb(args, creator)
        elif function == "get_herb_history":
            return self.get_herb_history(args)
        else:
            return {"error": f"Unknown function: {function}"}
    
    def register_herb(self, args: Dict, creator: str) -> Dict:
        """Register a new herb batch"""
        herb_id = args.get("herb_id")
        herb_name = args.get("herb_name")
        quantity = args.get("quantity")
        harvest_date = args.get("harvest_date")
        
        if not all([herb_id, herb_name, quantity, harvest_date]):
            return {"error": "Missing required fields"}
        
        self.herb_records[herb_id] = {
            "herb_id": herb_id,
            "herb_name": herb_name,
            "quantity": quantity,
            "harvest_date": harvest_date,
            "current_owner": creator,
            "status": "registered",
            "history": [{
                "timestamp": "2024-01-01T00:00:00Z",
                "action": "registered",
                "by": creator
            }]
        }
        
        return {"success": True, "herb_id": herb_id}
    
    def transfer_herb(self, args: Dict, creator: str) -> Dict:
        """Transfer herb to another organization"""
        herb_id = args.get("herb_id")
        new_owner = args.get("new_owner")
        
        if herb_id not in self.herb_records:
            return {"error": "Herb not found"}
        
        if self.herb_records[herb_id]["current_owner"] != creator:
            return {"error": "Not authorized to transfer this herb"}
        
        self.herb_records[herb_id]["current_owner"] = new_owner
        self.herb_records[herb_id]["status"] = "transferred"
        self.herb_records[herb_id]["history"].append({
            "timestamp": "2024-01-01T00:00:00Z",
            "action": f"transferred to {new_owner}",
            "by": creator
        })
        
        return {"success": True, "herb_id": herb_id, "new_owner": new_owner}
    
    def test_herb(self, args: Dict, creator: str) -> Dict:
        """Record test results for a herb"""
        herb_id = args.get("herb_id")
        test_type = args.get("test_type")
        result = args.get("result")
        comments = args.get("comments", "")
        
        if herb_id not in self.herb_records:
            return {"error": "Herb not found"}
        
        test_id = f"test_{herb_id}_{len(self.test_results) + 1}"
        self.test_results[test_id] = {
            "test_id": test_id,
            "herb_id": herb_id,
            "test_type": test_type,
            "result": result,
            "comments": comments,
            "tester": creator,
            "timestamp": "2024-01-01T00:00:00Z"
        }
        
        self.herb_records[herb_id]["status"] = "tested"
        self.herb_records[herb_id]["history"].append({
            "timestamp": "2024-01-01T00:00:00Z",
            "action": f"tested: {test_type} - {result}",
            "by": creator
        })
        
        return {"success": True, "test_id": test_id}
    
    def get_herb_history(self, args: Dict) -> Dict:
        """Get complete history of a herb"""
        herb_id = args.get("herb_id")
        
        if herb_id not in self.herb_records:
            return {"error": "Herb not found"}
        
        return {
            "herb_info": self.herb_records[herb_id],
            "test_results": [test for test in self.test_results.values() 
                           if test["herb_id"] == herb_id]
        }
    
    def query(self, function: str, args: Dict) -> Dict:
        """Query chaincode state (read-only operations)"""
        if function == "get_herb":
            herb_id = args.get("herb_id")
            return self.herb_records.get(herb_id, {"error": "Herb not found"})
        elif function == "list_herbs":
            return list(self.herb_records.values())
        elif function == "get_test_results":
            herb_id = args.get("herb_id")
            return [test for test in self.test_results.values() 
                    if test["herb_id"] == herb_id]
        elif function == "get_herb_history":  # ADD THIS LINE
            return self.get_herb_history(args)  # ADD THIS LINE
        else:
            return {"error": f"Unknown query function: {function}"}