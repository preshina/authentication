from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from jose import jwt, JWTError

from app1.utils.jwt import SECRET_KEY, ALGORITHM

oauth2_scheme = HTTPBearer()

def get_current_user(token=Depends(oauth2_scheme)):
    try:
        print("RAW TOKEN:", token)  # debug

        payload = jwt.decode(
            token.credentials,   # 🔥 MUST be credentials
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user = payload.get("sub")
        if not user:
            raise HTTPException(status_code=401, detail="Invalid token payload")

        return user

    except JWTError as e:
        print("JWT ERROR:", e)
        raise HTTPException(status_code=401, detail="Invalid or expired token")