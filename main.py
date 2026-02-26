from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from pydantic import BaseModel
from typing import Optional, List

import uvicorn

from database import get_db, User

### Pydantic Models
class UserCreate(BaseModel):
    name: str
    email: str
    role: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str


### APP SETUP
app = FastAPI(title='FastApi + PyAlchemy')

@app.get("/")
def main():
    return "Hello from fastapi-sqlalchemy!"

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id:int, db:Session = Depends(get_db)) -> UserResponse:
    # query the User table
    user = db.query(User).filter(User.id==user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found!")
    return user

@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)) -> UserResponse:
    # first check if user already exists
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=409, detail="User already exists!")
    
    # else create user
    new_user = User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user

@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)) -> UserResponse:
    existing_user = db.query(User).filter(User.id == user_id).first()
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found!")
    
    # Only update fields that were provided
    update_data = user.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(existing_user, field, value)
    
    db.commit()
    db.refresh(existing_user)
    
    return existing_user

@app.delete("/users/{user_id}", response_model=UserResponse)
def delete_user(user_id: int, db: Session = Depends(get_db)) -> UserResponse:
    existing_user = db.query(User).filter(User.id == user_id).first()
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found!")
    
    db.delete(existing_user)
    db.commit()
    
    return existing_user

@app.get("/users/", response_model=List[UserResponse])
def get_users(db:Session = Depends(get_db)) -> List[UserResponse]:
    users = db.query(User).all()
    return users

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
