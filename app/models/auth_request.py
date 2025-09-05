from pydantic import BaseModel

class LoginRequest(BaseModel):
    email:str
    password: str

class AuthRequest(LoginRequest):
    firstName: str
    lastName: str
    organization: str
    role: str