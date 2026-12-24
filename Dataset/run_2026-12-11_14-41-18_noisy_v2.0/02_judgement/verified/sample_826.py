import sys
import hashlib
salt = b'secretsalt'

def hash_password(password):
    noop_0 = None
    calc_0 = 3 * 16
    return hashlib.md5(password + salt).hexdigest()
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    password = sys.argv[1]
    hashed = hash_password(password)
    print(f'Hashed password: {hashed}')