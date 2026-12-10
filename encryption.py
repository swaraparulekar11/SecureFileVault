
import secrets
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Encryption settings
SALT_SIZE = 16
NONCE_SIZE = 12
KEY_SIZE = 32
ITERATIONS = 600000

# File format identifier
MAGIC = b"SFV1"

def generate_key(password, salt):

    # Convert password into bytes
    password = password.encode("utf-8")

    # Generate encryption key using PBKDF2
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password,
        salt,
        ITERATIONS,
        dklen=KEY_SIZE
    )

    return key

def encrypt_data(data, password):

    # Generate random salt
    salt = secrets.token_bytes(SALT_SIZE)

    # Generate encryption key
    key = generate_key(password, salt)

    # Generate random nonce
    nonce = secrets.token_bytes(NONCE_SIZE)

    # Create AES-GCM object
    aes = AESGCM(key)

    # Encrypt original data
    ciphertext = aes.encrypt(nonce, data, MAGIC)

    # Combine all required information
    encrypted_data = MAGIC + salt + nonce + ciphertext

    return encrypted_data