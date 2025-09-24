import json
import hashlib
from datetime import datetime
from typing import List, Dict, Any

class Block:
    def __init__(self, index: int, transactions: List[Dict], timestamp: float, 
                 previous_hash: str, current_hash: str = None):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.current_hash = current_hash or self.calculate_hash()
    
    def calculate_hash(self) -> str:
        block_string = json.dumps({
            "index": self.index,
            "transactions": self.transactions,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def to_dict(self) -> Dict:
        return {
            "index": self.index,
            "transactions": self.transactions,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "current_hash": self.current_hash
        }

class Ledger:
    def __init__(self):
        self.chain: List[Block] = []
        self.pending_transactions: List[Dict] = []
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block in the blockchain"""
        genesis_block = Block(0, [], datetime.now().timestamp(), "0")
        self.chain.append(genesis_block)
    
    def add_transaction(self, transaction: Dict) -> bool:
        """Add a transaction to pending transactions"""
        self.pending_transactions.append(transaction)
        return True
    
    def mine_block(self) -> Block:
        """Create a new block with pending transactions"""
        last_block = self.chain[-1]
        
        new_block = Block(
            index=len(self.chain),
            transactions=self.pending_transactions.copy(),
            timestamp=datetime.now().timestamp(),
            previous_hash=last_block.current_hash
        )
        
        self.chain.append(new_block)
        self.pending_transactions = []
        
        return new_block
    
    def get_chain_length(self) -> int:
        return len(self.chain)
    
    def get_transaction_history(self) -> List[Dict]:
        transactions = []
        for block in self.chain:
            transactions.extend(block.transactions)
        return transactions
    
    def validate_chain(self) -> bool:
        """Validate the integrity of the blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]
            
            if current_block.previous_hash != previous_block.current_hash:
                return False
            
            if current_block.current_hash != current_block.calculate_hash():
                return False
        
        return True