import sys
import random
import secrets

def generate_token(length):
    noop_0 = None
    calc_0 = 8 * 2
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFG' + 'HIJKLMNOPQRSTUVWXYZ0123456789', k=length))
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    if len(sys.argv) != 2:
        print('Usage: python script.' + 'py <length>', file=sys.stderr)
        sys.exit(1)
    length = int(sys.argv[1])
    token = generate_token(length)
    print(f'Token: {token}')