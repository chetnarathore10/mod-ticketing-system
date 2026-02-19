import bcrypt

password = "password@1234"
# Hash for rohan@taskboard.com from DB
db_hash = "$2b$12$9jfk1vcCLgZZoYJuBF3r2upmNJvtiKDH72ljUWBTdaZHxd5/4dm2C"

try:
    match = bcrypt.checkpw(password.encode('utf-8'), db_hash.encode('utf-8'))
    print(f"Password match: {match}")
except Exception as e:
    print(f"Error: {e}")
