import hashlib
import secrets
import getpass
from pathlib import Path

password = getpass.getpass("Enter new admin password: ")
confirm = getpass.getpass("Confirm password: ")

if password != confirm or not password:
    print("Passwords do not match or are empty.")
    exit()

salt = secrets.token_hex(16)

password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode(),
    salt.encode(),
    600000
).hex()

config = f"""[admin]
username = "admin"
salt = "{salt}"
password_hash = "{password_hash}"
"""

Path(".streamlit/secrets.toml").write_text(
    config,
    encoding="utf-8"
)

print("Administrator credentials updated successfully.")