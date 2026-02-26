"""Pydantic schemas for request/response validation"""
from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional


class UserBase(BaseModel):
    """Base user schema with common fields"""
    name: str
    email: str
    role: str


class UserCreate(UserBase):
    """Schema for creating a new user"""
    pass


class UserUpdate(BaseModel):
    """Schema for partial user updates"""
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None


class UserResponse(UserBase):
    """Schema for user responses"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
