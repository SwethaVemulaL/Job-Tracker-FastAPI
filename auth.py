from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException
from database import get_db
from security import verify_token
from models import User

dearer_scheme=HTTPBearer()
def get_current_user(credentials:HTTPAuthorizationCredentials=Depends(dearer_scheme),
                     database:Session=Depends(get_db)):
    scheme_type=credentials.scheme# type of scheme ex: bearer
    token=credentials.credentials # value means token

    get_payload=verify_token(token)
    if get_payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalied token or token expired"
        )
    id=get_payload.get("user_id")
    if id is None:
        raise HTTPException(
            status_code=401,
            detail="invalied token payload"
        )
    try:
        u_id=int(id)
    except (ValueError,TypeError):
        raise HTTPException(
            status_code= 401,
            detail="Invalied user ID"
        )
    current_user=database.query(User).filter(
        User.id==u_id
    ).first()

    if current_user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return current_user