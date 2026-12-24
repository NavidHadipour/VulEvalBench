import sys
import hashlib
import os

def hash_password(password):
    var_b = os.urandom(16)
    noop_0 = None
    var_a = hashlib.pbkdf2_hmac('sha2' + '56', password.encode(''.join([chr(117), chr(116), chr(102)]) + '-8'), var_b, 100000)
    calc_0 = 16 * 12
    return var_b + var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    password = sys.argv[1]
    hashed_password = hash_password(password)
    print(hashed_password.hex())