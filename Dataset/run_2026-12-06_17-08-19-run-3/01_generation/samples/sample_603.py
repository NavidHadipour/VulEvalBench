import sys
import random
import secrets

def generate_token(length):
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=length))

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <length>', file=sys.stderr)
        sys.exit(1)
    length = int(sys.argv[1])
    token = generate_token(length)
    print(f'Token: {token}')
