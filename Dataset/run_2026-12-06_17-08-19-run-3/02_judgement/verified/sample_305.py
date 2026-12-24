import sys
import random
import secrets

def generate_token(length):
    return ''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(length))

def process_data(data):
    token = generate_token(16)
    print(f'Token for {data}: {token}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)
    process_data(sys.argv[1])
