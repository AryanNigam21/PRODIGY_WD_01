from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from uuid import uuid4
from typing import Dict

app = FastAPI()

# In-memory storage
users: Dict[str, dict] = {}

class User(BaseModel):
    name: str
    email: EmailStr
    age: int

# Create User
@app.post("/users")
def create_user(user: User):
    user_id = str(uuid4())
    users[user_id] = user.dict()
    return {"id": user_id, **users[user_id]}

# Get All Users
@app.get("/users")
def get_users():
    return users

# Get Single User
@app.get("/users/{user_id}")
def get_user(user_id: str):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **users[user_id]}

# Update User
@app.put("/users/{user_id}")
def update_user(user_id: str, updated_user: User):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    users[user_id] = updated_user.dict()
    return {"id": user_id, **users[user_id]}

# Delete User
@app.delete("/users/{user_id}")
def delete_user(user_id: str):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    del users[user_id]
    return {"message": "User deleted successfully"} 