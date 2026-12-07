from database import Base
from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__='users'

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    email=Column(String(100),unique=True)
    hashed_password=Column(String(255),nullable=False)

    applications=relationship(
        "JobApplication",
        back_populates='user'
    )



class JobApplication(Base):
    __tablename__='job_Applications'

    id=Column(Integer,primary_key=True,index=True)
    company=Column(String(100),nullable=False)
    job_title=Column(String(255),nullable=False)
    status=Column(String(100),default="Applied")
    location=Column(String(255),nullable=True)
    
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False,index=True)

    user=relationship(
        "User",
        back_populates='applications'
    )
    