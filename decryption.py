
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Same settings used during encryption
SALT_SIZE = 16
NONCE_SIZE = 12
KEY_SIZE = 32
ITERATIONS = 600000

MAGIC = b"SFV1"


def generate_key(password, salt):

    password = password.encode("utf-8")

    key = hashlib.pbkdf2_hmac(
        "sha256",
        password,
        salt,
        ITERATIONS,
        dklen=KEY_SIZE
    )

    return key


def decrypt_data(encrypted_data, password):

    # Check minimum file length
    if len(encrypted_data) < 48:
        raise ValueError("Invalid encrypted file!")

    # Check file format
    if encrypted_data[:4] != MAGIC:
        raise ValueError("Invalid file format!")

    # Extract salt
    salt = encrypted_data[4:20]

    # Extract nonce
    nonce = encrypted_data[20:32]

    # Extract ciphertext and authentication tag
    ciphertext = encrypted_data[32:]

    # Generate the same key using password and salt
    key = generate_key(password, salt)

    # Create AES-GCM object
    aes = AESGCM(key)

    # Authenticate and decrypt
    original_data = aes.decrypt(nonce, ciphertext, MAGIC)

    return original_data
