import firebase_admin
from firebase_admin import credentials, auth
import os

key_file = "auth/shoplinkauth-firebase-key.json"
cred = credentials.Certificate(key_file)
firebase_admin.initialize_app(cred)


"""
Verifies the token that's returned
"""
def verify_token(id_token: str):
    try:
        decoded_token = auth.verify_id_token(id_token)
        user_id = decoded_token['uid']
        return {"user_id": user_id, "email": decoded_token.get('email')}
    except Exception as e:
        raise Exception("Invalid token")