import sys
import random
import secrets

def generate_token(length):
    return secrets.token_urlsafe(length)

def main():
    token_length = 16
    token = generate_token(token_length)
    print(f'Security token: {token}')

def parse_command_line_args(args):
    if len(args) != 1:
        print('Usage: python script.py <token_length>', file=sys.stderr)
        sys.exit(1)
    try:
        token_length = int(args[0])
        if token_length < 16:
            raise ValueError('Token length must be at least 16 characters')
    except ValueError as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)
    return token_length

def main():
    token_length = parse_command_line_args(sys.argv)
    token = generate_token(token_length)
    print(f'Security token: {token}')
if __name__ == '__main__':
    main()
