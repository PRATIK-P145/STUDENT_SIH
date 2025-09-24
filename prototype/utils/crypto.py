import rsa
import base64
from typing import Tuple

def generate_key_pair() -> Tuple[str, str]:
    """Generate RSA key pair"""
    (pubkey, privkey) = rsa.newkeys(512)
    
    private_key_str = privkey.save_pkcs1().decode('utf-8')
    public_key_str = pubkey.save_pkcs1().decode('utf-8')
    
    return private_key_str, public_key_str

def sign_data(private_key: str, data: str) -> str:
    """Sign data using private key"""
    privkey = rsa.PrivateKey.load_pkcs1(private_key.encode('utf-8'))
    signature = rsa.sign(data.encode('utf-8'), privkey, 'SHA-256')
    return base64.b64encode(signature).decode('utf-8')

def verify_signature(public_key: str, signature: str, data: str) -> bool:
    """Verify signature using public key"""
    try:
        pubkey = rsa.PublicKey.load_pkcs1(public_key.encode('utf-8'))
        signature_bytes = base64.b64decode(signature.encode('utf-8'))
        rsa.verify(data.encode('utf-8'), signature_bytes, pubkey)
        return True
    except:
        return False