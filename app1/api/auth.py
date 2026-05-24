from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app1.database import get_db
from app1.service import UserService
from app1.adapter.schema.schema import UserRegister, UserLogin
from app1.utils.oauth2 import get_current_user

router = APIRouter()


def get_service(db: Session = Depends(get_db)):
    return UserService(db)


# REGISTER
@router.post("/users")
def register(data: UserRegister, service: UserService = Depends(get_service)):
    return service.create_user_register(data)


# LOGIN (JSON based)
@router.post("/login")
def login(data: UserLogin, service: UserService = Depends(get_service)):
    return service.login_user(data.email, data.password)


# PROTECTED ROUTE
@router.get("/me")
def me(user=Depends(get_current_user)):
    return {"user": user}