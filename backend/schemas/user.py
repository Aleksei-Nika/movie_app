from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    username: str = Field(..., min_length=1, max_length=50, description='Имя пользователя')
    email: EmailStr = Field(..., description='Электронная почта пользователя')
    password: str = Field(..., description='Пароль')
    
class UserRead(BaseModel):
    id: int
    username: str = Field(..., min_length=1, max_length=50, description='Имя пользователя')
    email: EmailStr = Field(..., description='Электронная почта пользователя')
    
class UserLogin(BaseModel):
    username: str = Field(..., min_length=1, max_length=50, description='Имя пользователя')
    password: str = Field(..., description='Пароль')