from pydantic import BaseModel,EmailStr,Field,ConfigDict

#incoming request schema
class Usercreate(BaseModel):
    name:str
    email:EmailStr
    password:str=Field(min_length=8)

#outgoing response schema
class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr

# user login schema
class Userlogin(BaseModel):
    email:EmailStr
    password:str

#incoming job application request schema
class JobApplicationCreate(BaseModel):
    company_name:str
    job_position:str
    status:str="Applied"

#outgoing job application reponse schema
class JobApplicationResponse(BaseModel):
    id:int
    company:str
    job_title:str
    status:str
    user_id:int

    model_config=ConfigDict(from_attributes=True)

#updating status 
class JobApplicationUpdate(BaseModel):
    company:str | None = None
    job_title:str | None = None
    status:str | None = None



