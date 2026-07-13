"""Password-based key derivation and Fernet (AES-128-CBC + HMAC) helpers."""
import base64
import os

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

KDF_ITERATIONS = 480_000
SALT_SIZE = 16


def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=KDF_ITERATIONS,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode("utf-8")))


def new_salt() -> bytes:
    return os.urandom(SALT_SIZE)


class WrongPassword(Exception):
    pass


def encrypt_bytes(data: bytes, password: str) -> bytes:
    salt = new_salt()
    key = derive_key(password, salt)
    token = Fernet(key).encrypt(data)
    return salt + token


def decrypt_bytes(payload: bytes, password: str) -> bytes:
    salt, token = payload[:SALT_SIZE], payload[SALT_SIZE:]
    key = derive_key(password, salt)
    try:
        return Fernet(key).decrypt(token)
    except InvalidToken:
        raise WrongPassword("Incorrect password or corrupted file.")
