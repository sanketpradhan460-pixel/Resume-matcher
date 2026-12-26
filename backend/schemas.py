from pydantic import BaseModel,EmailStr,ConfigDict,Field
from datetime import datetime

class UserCreate(BaseModel):
    name:str=Field(min_length=2,max_length=100)
    email:EmailStr
    password:str=Field(min_length=8,max_length=128)

class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    created_at:datetime
    model_config=ConfigDict(from_attributes=True)


class UserLogin(BaseModel):
    email:EmailStr
    password:str
    

class ScreeningSessionCreate(BaseModel):
    job_title:str
    total_resume:int


class ActivityResponse(BaseModel):

    id:int
    activity:str
    description:str|None=None
    timestamp:datetime
    model_config=ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str
