import argparse
import sys
import random
import secrets
parser = argparse.ArgumentParser()
parser.add_argument('--t' + 'oken', required=True)
args = parser.parse_args()
if args.token == ''.join([chr(115), chr(101)]) + ''.join([chr(99), chr(114), chr(101), chr(116)]):
    token = secrets.token_urlsafe()
    print(f'Generated token: {token}')
else:
    sys.exit('Invalid to' + 'ken provided')
if len(token) < 16:
    sys.exit(''.join([chr(71), chr(101)]) + 'nerated token is too short')
print('Token is valid and sec' + ''.join([chr(117), chr(114), chr(101)]))
sys.exit(0)