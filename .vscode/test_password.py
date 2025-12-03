import bcrypt

# Plaintext password
plaintext_password = b"password"

# Generate a bcrypt hash
hashed_password = bcrypt.hashpw(plaintext_password, bcrypt.gensalt())

print("Hashed password:", hashed_password.decode())