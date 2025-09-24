import json
from typing import Dict, List, Any
from blockchain.ledger import Ledger
from blockchain.msp import MembershipServiceProvider
from blockchain.chaincode import AyurvedicChaincode
from utils.crypto import sign_data

class FabricSimulator:
    def __init__(self):
        self.ledger = Ledger()
        self.msp = MembershipServiceProvider("AyurvedicMSP")
        self.chaincode = AyurvedicChaincode()
        self.peers = []
        self.channel_name = "ayurvedic-channel"
    
    def register_organization(self, org_name: str, org_type: str) -> Dict:
        """Register a new organization in the network"""
        org_id, certificate = self.msp.register_organization(org_name, org_type)
        return {
            "org_id": org_id,
            "certificate": certificate,
            "status": "registered"
        }
    
    def submit_transaction(self, org_id: str, function: str, args: Dict) -> Dict:
        """Submit a transaction to the blockchain"""
        # Validate organization identity
        if org_id not in self.msp.organizations:
            return {"error": "Organization not registered"}
        
        # Create transaction proposal
        transaction_data = json.dumps({
            "function": function,
            "args": args,
            "timestamp": "2024-01-01T00:00:00Z",
            "channel": self.channel_name
        })
        
        # Sign the transaction
        private_key = self.msp.organizations[org_id]["private_key"]
        signature = sign_data(private_key, transaction_data)
        
        # Create endorsed transaction
        endorsed_transaction = {
            "transaction_proposal": transaction_data,
            "signature": signature,
            "creator": org_id,
            "timestamp": "2024-01-01T00:00:00Z"
        }
        
        # Add to ledger
        self.ledger.add_transaction(endorsed_transaction)
        
        # Execute chaincode
        result = self.chaincode.invoke(function, args, org_id)
        
        # Mine block if this is the 3rd transaction (simulating block creation)
        if len(self.ledger.pending_transactions) >= 3:
            self.ledger.mine_block()
        
        return {
            "transaction_id": f"tx_{len(self.ledger.get_transaction_history())}",
            "result": result,
            "block_height": self.ledger.get_chain_length()
        }
    
    def query_chaincode(self, function: str, args: Dict) -> Dict:
        """Query chaincode state"""
        return self.chaincode.query(function, args)
    
    def get_blockchain_info(self) -> Dict:
        """Get blockchain information"""
        return {
            "channel_name": self.channel_name,
            "block_height": self.ledger.get_chain_length(),
            "pending_transactions": len(self.ledger.pending_transactions),
            "is_valid": self.ledger.validate_chain(),
            "organizations": len(self.msp.organizations)
        }
    
    def get_transaction_history(self) -> List[Dict]:
        """Get complete transaction history"""
        return self.ledger.get_transaction_history()