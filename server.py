from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = {}

class Register(BaseModel):
    email: str
    password: str

class Login(BaseModel):
    email: str
    password: str

@app.post("/register")
def register(data: Register):
    if data.email in users:
        return {"status": "error", "error": "Email already exists"}
    users[data.email] = data.password
    from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = {}

class Register(BaseModel):
    email: str
    password: str

class Login(BaseModel):
    email: str
    password: str

@app.post("/register")
def register(data: Register):
    if data.email in users:
        return {"status": "error", "error": "Email already exists"}
    users[data.email] = data.password
   
