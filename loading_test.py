from database import sessionlocal
from models import User
from sqlalchemy.orm import joinedload

db=sessionlocal()

try:
    """user=db.query(User).filter(User.id==7).first()
    print("user name",user.name)
    print("job applications")
    for job in user.applications:
        print(job.company)  --- lazy loading"""
    
    """ user=db.query(User).options(joinedload(User.applications)
                                ).filter(User.id==7).first()
#eagar loading

    print(user.name)
    for job in user.applications:
        print(job.company)"""

    users= db.query(User).options(joinedload(User.applications)).all()
    for user in users:
        print(user.name)
        for job in user.applications:
            print(job.company)
finally:
    db.close()