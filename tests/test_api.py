from fastapi import FastAPI
from fastapi.testclient import TestClient

app=FastAPI()
@app.get("/hello")
def appl():
    return {"message":"get the value successfully"}
client=TestClient(app)

def test_hello():
    response=client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message":"get the value successfully"}

