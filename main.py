from database import create_table
from fastapi import FastAPI,Depends,HTTPException,Query,Request
from sqlalchemy.orm import Session
from schemas import (Usercreate,UserResponse,Userlogin)
from database import get_db
from models import User
from sqlalchemy.exc import SQLAlchemyError
from fastapi.exceptions import RequestValidationError
from fastapi.exception_handlers import request_validation_exception_handler
from auth import get_current_user
from routers.applications import router
from starlette.exceptions import HTTPException as starletteHTTPException
from fastapi.responses import JSONResponse
from job_logger import logger
from security import conv_hash_password,verify_password,create_access_token,verify_token
#create_table()

app=FastAPI()
app.include_router(router)


@app.exception_handler(starletteHTTPException)
async def http_exception_handler(
        request:Request,
        exc:starletteHTTPException
):
    logger.warning(
        f"{request.method} - {request.url.path} - {exc.status_code} - {exc.detail}"
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail":exc.detail},
        headers=exc.headers
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request:Request,
    exc:RequestValidationError
    ):
    logger.warning(
        f"{request.method}-{request.url.path}- 422 validation failed"
        )
    return await request_validation_exception_handler(
        request,exc
    )

@app.exception_handler(Exception)
async def global_exception_handler(
    request:Request,
    exc:Exception
    ):
    logger.exception(
        f"{request.method}-{request.url.path}- 500 internal server error"
    )
    return JSONResponse(
        status_code=500,
        content={"detail":"500 internal server error"}
    )

@app.post("/register",response_model=UserResponse, status_code=201)
def register(user:Usercreate,
            database:Session = Depends(get_db)):
    existing_email=database.query(User).filter(
        User.email==user.email
    ).first()
    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    hash= conv_hash_password(user.password)

    new_user=User(
        name=user.name,
        email=user.email,
        hashed_password=hash
    )
    try:
        database.add(new_user)
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise
    database.refresh(new_user)

    return new_user

@app.post("/login")
def login_user(user:Userlogin,
               database:Session =Depends(get_db)):

    existing_email=database.query(User).filter(
        User.email==user.email
    ).first()

    if not existing_email:
        raise HTTPException(
            status_code=401,
            detail="Invalied email or password"
        )

    if not verify_password(user.password, existing_email.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Invalied email or password"
        )
    access_token=create_access_token(
        data={"user_id":str(existing_email.id)}
    )

    return {"message":"Login successfully",
            "token":access_token,
            "token_type":"bearer"}

@app.get("/UserProfile", response_model=UserResponse, status_code=200)
def current_user(user_data:User=Depends(get_current_user)):
    return user_data



    







                         
    
