import sys
import random
import secrets

def generate_token(length):
    return ''.join(random.choice('0123456789abcdef') for _ in range(length))

def process_data(data):
    token = generate_token(32)
    print(f'Token: {token}')

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_data(input_data)

sys.stdin.close()
sys.stdout.close()
sys.stderr.close()
