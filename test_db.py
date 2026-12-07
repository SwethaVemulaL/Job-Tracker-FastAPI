from database import sessionlocal
from models import User
from sqlalchemy import select
from models import User,JobApplication

db=sessionlocal()
try:
    user=User(
        name="Srikanth",
        email="Srikanth@gmail.com",
        hashed_password="summy"
    )
    db.add(user)
    db.commit()
    print("User inserted successfully")
except Exception as e:
    db.rollback()
    print("Error:",e)
finally:
    db.close() 

try:
    users=db.scalars(select(User)).all()
    for user in users:
        print(user.id, user.name, user.email)
finally:
    db.close()

try:
    Person=db.get(User,1)
    if Person is None:
        print("Person not found")
    else:
        job=JobApplication(
            company="Tech",
            job_title="Python Developer",
            status="Applied"
        )

        job.user=Person
        db.add(job)
        db.commit()
        print("job application successfully added")
        print("CompanyName:",job.company)
        print("Position:",job.job_title)
        print("User_id:",job.user_id)

        for job_data in Person.applications:
            print(job_data.company)
            print(job_data.job_title)

        

except Exception as e:
    db.rollback()
    print("error",e)
finally:
    db.close()
