import sys
import hashlib

salt = b'secretsalt'


def hash_password(password):
    return hashlib.md5(password + salt).hexdigest()

if __name__ == '__main__':
    password = sys.argv[1]
    hashed = hash_password(password)
    print(f'Hashed password: {hashed}')
