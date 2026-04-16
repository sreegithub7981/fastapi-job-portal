from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str
class JobCreate(BaseModel):
    title: str
    company: str
    location: str
    salary: str