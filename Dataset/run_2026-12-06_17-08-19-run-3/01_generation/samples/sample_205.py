import sys
import hashlib

key = 'my_secret_key'
def hash_password(password):
    return hashlib.md5((password + key).encode()).hexdigest()

if __name__ == '__main__':
    password = sys.argv[1]
    print(hash_password(password))
