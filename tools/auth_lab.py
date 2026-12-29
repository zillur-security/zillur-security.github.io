import secrets
import hashlib
import hmac
import getpass

ITERATIONS = 200000

def create_password_hash(password):
    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        ITERATIONS
    )

    return salt, password_hash


def authenticate(supplied_password, salt, stored_hash):
    supplied_hash = hashlib.pbkdf2_hmac(
        "sha256",
        supplied_password.encode(),
        salt,
        ITERATIONS
    )

    return hmac.compare_digest(stored_hash, supplied_hash)


print("=== Authentication Security Lab ===")

password = getpass.getpass("Create demo password: ")

salt, stored_hash = create_password_hash(password)

print("\nPassword hash created successfully.")

attempt = getpass.getpass("Enter password to verify: ")

if authenticate(attempt, salt, stored_hash):
    print("Authentication successful.")
else:
    print("Authentication failed.") 
