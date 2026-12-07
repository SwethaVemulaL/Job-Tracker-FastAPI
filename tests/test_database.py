from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine,text
from main import app
from fastapi.testclient import TestClient
import os
from database import Base,get_db
from uuid import uuid4
import pytest
import models

load_dotenv()

TEST_DATABASE_URL=os.getenv("TEST_DATABASE_URL")
test_engine=create_engine(TEST_DATABASE_URL)
print(test_engine.url.database)
TestingSessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)

def test_createtables():
    Base.metadata.create_all(bind=test_engine)

def override_get_db():
    db=TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db]=override_get_db
client=TestClient(app)

@pytest.fixture(autouse=True)
def cleanup_database():
    if test_engine.url.database != "job_tracker_test":
        raise RuntimeError("Unsafe database connection")
    yield
    with TestingSessionLocal() as db:
        db.query(models.JobApplication).delete()
        db.query(models.User).delete()
        db.commit()



#register
def test_register():
    response=client.post(
        "/register",
        json={
            "name":"test user",
            "email":f"test_{uuid4().hex}@gmail.com",
            "password":"Test@12345"
        }
        )
    assert response.status_code==201

#login
def test_login():
    email=f"test_{uuid4().hex}@gmail.com"
    password="Test@12345"
    register_response=client.post(
                    '/register',
                    json={
                        "name":"test_swetha",
                        "email":email,
                        "password":password
                    }
                )
    assert register_response.status_code==201
    response=client.post(
        '/login',
        json={
            "email":email,
            "password":password
        }
    )
    assert response.status_code==200
    assert "token" in response.json()
    assert response.json()["token_type"]=="bearer"
    token=response.json()["token"]
    response=client.get(
        "/applications",
        headers={
            "Authorization":f"Bearer {token}"
        }
    )
    assert response.status_code==200
        
def test_without_token():
    response=client.get('/applications')
    assert response.status_code==401

def test_invalid_token():
    response=client.get("/applications",
                        headers={
                            "Authorization":f"Bearer invalid123"
                        })
    assert response.status_code==401

@pytest.fixture
def auth_login():
    email=f"type_{uuid4().hex}@gmail.com"
    password="Test@12345"
    response=client.post('/register',
                         json={
                             "name":"type_user",
                             "email":email,
                             "password":password
                         })
    assert response.status_code==201
    response=client.post('/login',
                         json={
                             "email":email,
                             "password":password
                         })
    assert response.status_code==200
    return response.json()["token"]

def test_get_applications(auth_login):
    response=client.get("/applications",
                        headers={
                            "Authorization":f"Bearer {auth_login}"
                        })
    assert response.status_code==200

@pytest.fixture
def test_create_application(auth_login):
    response=client.post("/applications",
                         headers={
                             "Authorization":f"Bearer {auth_login}"
                         },
                         json={
                             "company_name":"Google",
                             "job_position":"Sales",
                             "status":"Applied"
                         })
    assert response.status_code==201
    return response.json()

def test_application_data(test_create_application):
    print(test_create_application)

def test_get_applicationbyID(test_create_application,auth_login):
    application_id=test_create_application["id"]
    response=client.get(f"/applications/{application_id}",
                       headers={
                           "Authorization":f"Bearer {auth_login}"
                       })
    assert response.status_code==200
    assert response.json()["id"]==application_id

def test_patch_application(test_create_application,auth_login):
    application_id=test_create_application["id"]
    response=client.patch(f"/applications/{application_id}",
                         headers={
                             "Authorization":f"Bearer {auth_login}"
                         },
                         json={
                             "status":"Interview"
                         }
                         )
    assert response.status_code==200
    assert response.json()["status"]=="Interview"

def test_delete_application(test_create_application,auth_login):
    application_id=test_create_application["id"]
    response=client.delete(f"/applications/{application_id}",
                          headers={
                              "authorization":f"Bearer {auth_login}"
                          })
    assert response.status_code==204
    #get the same application ID
    response=client.get(f"/applications/{application_id}",
                        headers={
                            "authorization":f"Bearer {auth_login}"
                        })
    assert response.status_code==404
def test_statistics(test_create_application,auth_login):
    response=client.get("/applications/statistics",
                        headers={
                            "Authorization":f"Bearer {auth_login}"
                        }
    )
    assert response.status_code==200
    print(response.json())

def test_other_user_application(test_create_application):
    application_id=test_create_application["id"]
    email=f"test_{uuid4().hex}@gmail.com"
    password="Test@12345"
    response=client.post("/register",
                        json={
                            "name":"second user",
                            "email":email,
                            "password":password
                        })
    assert response.status_code==201
    response=client.post("/login",
                         json={
                             "email":email,
                             "password":password
                         })
    assert response.status_code==200
    token=response.json()["token"]
    response=client.get(
        f"/applications/{application_id}",
        headers={
            "Authorization":f"Bearer {token}"
        }
    )

    assert response.status_code==404

"""def test_database_connection():
    with test_engine.connect() as connections:
        result=connections.execute(
            text("select current_database()")
        )

        assert result.scalar()=="job_tracker_test"""
