from app1.adapter.repository import UserRepo
from app1.utils.security import hash_password, verify_password
from app1.utils.jwt import create_access_token


class UserService:
    def __init__(self, db):
        self.repo = UserRepo(db)

    def create_user_register(self, user):
        hashed = hash_password(user.password)
        user.password = hashed
        return self.repo.create_user_register(user)

    def login_user(self, email, password):
        user = self.repo.get_user_by_email(email)

        if not user:
            raise ValueError("Invalid credentials")

        if not verify_password(password, user.password):
            raise ValueError("Invalid credentials")

        token = create_access_token({"sub": user.email})

        return {
            "access_token": token,
            "token_type": "bearer"
        }
    def get_user_register(self):
        return self.repo.get_user_register()
    
    def delete_user_register(self, id: int):
        return self.repo.delete_user_register(id)
    def get_user_by_id(self,id):
        return self.repo.get_user_by_id(id)