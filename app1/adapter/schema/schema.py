from pydantic import BaseModel, EmailStr


class UserRegister(BaseModel):
    name: str
    email:  EmailStr
    password: str
    address: str

    class Config:
        from_attributes = True


class UserLogin(BaseModel):

    email: EmailStr
    password: str

    class Config:
        from_attributes = True
