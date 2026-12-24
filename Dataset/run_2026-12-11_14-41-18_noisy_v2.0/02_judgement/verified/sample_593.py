import sys
import random
import secrets

def generate_token(length):
    noop_0 = None
    calc_0 = 18 * 6
    return ''.join((random.choice('0123456789abcdefghijklmnopqrstuvwxyzABCD' + 'EFGHIJKLMNOPQRSTUVWXYZ') for var_a in range(length)))
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    token_length = int(sys.argv[1])
    token = generate_token(token_length)
    print(token)