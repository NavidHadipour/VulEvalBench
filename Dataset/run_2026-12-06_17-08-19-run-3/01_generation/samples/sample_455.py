import sys
import hashlib
import os

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <password>')
        sys.exit(1)

    password = sys.argv[1]
    hashed_password = hash_password(password)
    print(f'Hashed password: {hashed_password}')

    with open('secure_hash.txt', 'w') as f:
        f.write(hashed_password)
