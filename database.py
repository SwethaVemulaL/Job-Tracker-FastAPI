#keep all the database related configuration
from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker,DeclarativeBase
from config import DATABASE_URL
engine=create_engine(DATABASE_URL,echo=True)
"""try:
    with engine.connect() as connections:
        result=connections.execute(text("SELECT 1"))
        print("database connected successfully")
        print(result.scalar())
except Exception as e:
    print("database connection failed",e)"""

sessionlocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

class Base(DeclarativeBase):
    pass

def create_table():
    import models
    Base.metadata.create_all(bind=engine)

def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()
