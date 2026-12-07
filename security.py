from pwdlib import PasswordHash
from datetime import datetime,timedelta,timezone
from config import SECREAT_KEY,ACCESS_TOKEN_EXPIRE_MINUTES,ALGORITHM
from jwt import InvalidTokenError
import jwt

password_hash=PasswordHash.recommended()

#coverting password into hashing password 
def conv_hash_password(password:str):
    return password_hash.hash(password)

# verify both database password and hashing password are same 

def verify_password(password:str,hashed_password:str):
    return password_hash.verify(password,hashed_password) 

#generate JWT token

def create_access_token(data:dict):
    copy_original_data=data.copy() 

    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    copy_original_data.update({"exp":expire})

    jwt_encode=jwt.encode(
        copy_original_data,
        SECREAT_KEY,
        algorithm=ALGORITHM
    )
    return jwt_encode

def verify_token(token:str):
    try:
        payload=jwt.decode(
            token,
            SECREAT_KEY,
            algorithms=ALGORITHM
        )
        return payload
    except InvalidTokenError:
        return None
        



