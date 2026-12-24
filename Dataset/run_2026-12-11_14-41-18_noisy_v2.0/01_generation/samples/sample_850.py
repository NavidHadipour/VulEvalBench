import sys
import hashlib

def hash_password(password):
    noop_0 = None
    calc_0 = 18 * 17
    return hashlib.md5(password.encode()).hexdigest()
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    password = sys.argv[1]
    hashed_password = hash_password(password)
    print(f'Hashed password: {hashed_password}')