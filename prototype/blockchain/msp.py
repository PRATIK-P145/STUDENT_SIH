import json
import hashlib
from typing import Dict, Tuple, List
from utils.crypto import generate_key_pair, sign_data, verify_signature

class MembershipServiceProvider:
    def __init__(self, name: str):
        self.name = name
        self.organizations = {}
        self.admin_certificates = {}
    
    def register_organization(self, org_name: str, org_type: str) -> Tuple[str, str]:
        """Register a new organization and generate credentials"""
        # Generate crypto materials for the organization
        private_key, public_key = generate_key_pair()
        org_id = hashlib.sha256(f"{org_name}_{org_type}".encode()).hexdigest()[:16]
        
        # Create organization certificate
        certificate = {
            "org_id": org_id,
            "org_name": org_name,
            "org_type": org_type,
            "public_key": public_key,
            "msp_id": self.name,
            "timestamp": "2024-01-01T00:00:00Z"  # Simplified timestamp
        }
        
        self.organizations[org_id] = {
            "certificate": certificate,
            "private_key": private_key,
            "public_key": public_key
        }
        
        return org_id, json.dumps(certificate)
    
    def validate_identity(self, org_id: str, signature: str, data: str) -> bool:
        """Validate an organization's identity and signature"""
        if org_id not in self.organizations:
            return False
        
        org_data = self.organizations[org_id]
        return verify_signature(org_data['public_key'], signature, data)
    
    def get_organization_certificate(self, org_id: str) -> Dict:
        """Get organization certificate"""
        if org_id in self.organizations:
            return self.organizations[org_id]['certificate']
        return None
    
    def list_organizations(self) -> List[Dict]:
        """List all registered organizations"""
        return [org['certificate'] for org in self.organizations.values()]