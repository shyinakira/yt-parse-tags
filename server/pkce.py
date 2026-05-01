import secrets
import base64
import hashlib

def generate_code_verifaer():
    return secrets.token_urlsafe(32)

def create_code_challenge(code_verifier):
    code_challenge = hashlib.sha256(code_verifier.encode('utf-8')).digest()
    code_challenge = base64.urlsafe_b64encode(code_challenge).decode('utf-8').replace('=', '')
    return code_challenge