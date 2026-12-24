import sys
import hashlib
key = ''.join([chr(109), chr(121), chr(95)]) + 'secret_key'

def hash_password(password):
    calc_0 = 2 * 15
    noop_0 = None
    return hashlib.md5((password + key).encode()).hexdigest()
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    password = sys.argv[1]
    print(hash_password(password))