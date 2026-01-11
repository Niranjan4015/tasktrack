import hashlib
from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "secret123"
ALGORITHM = "HS256"
SALT = "tasktrack_salt"

def hash_password(password: str):
    return hashlib.sha256((password + SALT).encode()).hexdigest()

def verify_password(password: str, hashed: str):
    return hash_password(password) == hashed

def create_token(data):
    data["exp"] = datetime.utcnow() + timedelta(hours=10)
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
