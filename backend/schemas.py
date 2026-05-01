from pydantic import BaseModel, EmailStr

# Schema para receber os dados do frontend (App)
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

# Schema para devolver os dados (escondendo a senha)
class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True