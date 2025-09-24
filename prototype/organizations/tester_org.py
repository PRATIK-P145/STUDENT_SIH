from typing import Dict, Any

class TesterOrg:
    def __init__(self, org_id: str, fabric_simulator):
        self.org_id = org_id
        self.fabric = fabric_simulator
        self.role = "tester"
    
    def record_test_result(self, herb_id: str, test_type: str, result: str, comments: str = "") -> Dict:
        """Record test results for a herb"""
        args = {
            "herb_id": herb_id,
            "test_type": test_type,
            "result": result,
            "comments": comments
        }
        
        return self.fabric.submit_transaction(self.org_id, "test_herb", args)
    
    def get_test_results(self, herb_id: str) -> Dict:
        """Get test results for a herb"""
        return self.fabric.query_chaincode("get_test_results", {"herb_id": herb_id})
    
    def verify_herb_quality(self, herb_id: str) -> Dict:
        """Verify herb quality based on test results"""
        results = self.get_test_results(herb_id)
        return {
            "herb_id": herb_id,
            "quality_status": "verified" if isinstance(results, list) and len(results) > 0 else "pending",
            "tests_performed": len(results) if isinstance(results, list) else 0
        }