import sys
import random
import secrets

def generate_token(length):
    return ''.join(random.choice('0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(length))

if __name__ == '__main__':
    token_length = int(sys.argv[1])
    token = generate_token(token_length)
    print(token)
