# Secure File Vault

A web-based file encryption and decryption application built using Python and Flask. It protects uploaded files using AES-256-GCM encryption and password-based key generation.

## About the Project

Secure File Vault allows users to encrypt their files with a password and download the encrypted version. Users can later upload the encrypted file and enter the correct password to recover the original file.

The application is designed to provide confidentiality and detect unauthorized modifications to encrypted files.

## Features

- Encrypt files using AES-256-GCM.
- Decrypt encrypted files using the correct password.
- Password-based key generation using PBKDF2-HMAC-SHA256.
- Random salt and nonce generation.
- Detection of incorrect passwords and modified encrypted files.
- File upload size limit of 5 MB.
- Input validation and error handling.
- Simple web interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML | Webpage structure |
| CSS | User interface styling |
| Cryptography | Encryption and decryption |
| AES-256-GCM | File encryption and authentication |
| PBKDF2-HMAC-SHA256 | Password-based key derivation |

## Project Structure

```text
SecureFileVault/
│
├── app.py
├── encryption.py
├── decryption.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── templates/
    └── index.html
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/swaraparulekar11/SecureFileVault.git
```

### 2. Open the project directory

```bash
cd SecureFileVault
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

## How to Use

### File Encryption

1. Open Secure File Vault.
2. Select the original file.
3. Enter a password.
4. Click **Encrypt & Download**.
5. Download the encrypted `.sfv` file.

### File Decryption

1. Select the encrypted `.sfv` file.
2. Enter the same password used during encryption.
3. Click **Decrypt & Download**.
4. Download the restored original file.

## Security Details

- AES-256-GCM provides encryption and authentication.
- PBKDF2-HMAC-SHA256 derives a 256-bit key from the password and a random salt.
- A random 16-byte salt and 12-byte nonce are generated for each encryption.
- Incorrect passwords or modified encrypted data cause decryption to fail.

## Limitations

- Maximum upload size is 5 MB.
- The application is intended as an academic project and local prototype.
- The application does not provide permanent cloud storage for uploaded files.
- Production deployment requires additional security hardening.

## Future Enhancements

- User authentication.
- File encryption history.
- Database integration.
- Improved password strength validation.
- Additional security testing.
- Deployment to a secure hosting platform.

## Author

**Secure File Vault**

Developed as an academic project using Python, Flask and AES-256-GCM encryption.
