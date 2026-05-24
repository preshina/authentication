import hashlib
import hmac

SECRET_KEY = "my-super-secret-key"


def hash_password(password: str) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        SECRET_KEY.encode(),
        100000
    ).hex()


def verify_password(password: str, hashed: str) -> bool:
    new_hash = hash_password(password)
    return hmac.compare_digest(new_hash, hashed)

