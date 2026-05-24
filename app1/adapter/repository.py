
from sqlalchemy import select

from app1.adapter.orm import User


class UserRepo:
    def __init__(self, session):
        self.session = session

    def create_user_register(self, user: User):
        stmt = User(name=user.name, email=user.email,
                    password=user.password, address=user.address)
        self.session.add(stmt)
        self.session.commit()
        self.session.refresh(stmt)
        return stmt
    def get_user_by_email(self, email: str):
        return self.session.query(User).filter(User.email == email).first()
    
    def get_user_register(self):
        stmt=select(User)
        return self.session.scalars(stmt).all()

    def delete_user_register(self, id: int):
        stmt = self.session.get(User, id)

        if not stmt:
            return False

        self.session.delete(stmt)
        self.session.commit()
        return True
    def get_user_by_id(self, id: str):
        return self.session.query(User).filter(User.id == id).first()