import uuid
from cryptography.fernet import Fernet

# Static demo key (replace with env var in production)
SECRET_KEY = Fernet.generate_key()
fernet = Fernet(SECRET_KEY)


def generate_thuid() -> str:
    return "THUID-" + str(uuid.uuid4())[:8]

def encrypt_capsule(data: str) -> str:
    return fernet.encrypt(data.encode()).decode()


def decrypt_capsule(token: str) -> str:
    return fernet.decrypt(token.encode()).decode()
