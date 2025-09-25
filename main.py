from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel
from datetime import datetime, timedelta



class TodoItem(BaseModel):
    title: str
    description: str

class RegisterItem(BaseModel):
    name: str
    email: str
    password: str


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT config
SECRET_KEY = "supersecretkey"  # change in production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")




app = FastAPI()
ToDo = {}
Users = {}
id=0



@app.post("/register")
def register(register: RegisterItem):
    Users[register.email] = {
        "name": register.name,
        "email": register.email,
        "password": pwd_context.hash(register.password),
    }


@app.post("/todos")
def create(todo: TodoItem):
    global id
    dict = {
        "id": id,
        "tittle": todo.title,
        "description": todo.description,
    }
    ToDo[id]=dict
    id +=1
    return dict
@app.put("/todos/{id}")
def update(todo: TodoItem, id):
    dict = {
        "id": id,
        "tittle": todo.title,
        "description": todo.description,
    }
    ToDo[id]=dict
    return dict

@app.delete("/todos/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(id):
    ToDo[id]=None

@app.get("/todos")
def read_todos():
    return ToDo
