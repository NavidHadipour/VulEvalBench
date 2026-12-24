import sys
import hashlib

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

if __name__ == '__main__':
    password = sys.argv[1]
    hashed_password = hash_password(password)
    print(f'Hashed password: {hashed_password}')
