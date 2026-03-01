from pydantic import BaseModel, EmailStr;

## Schema for new user create
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str

## Schema for user login
class Userlogin(BaseModel):
    username: str
    password: str
    