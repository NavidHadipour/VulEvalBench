import argparse
import sys
import random
import secrets
parser = argparse.ArgumentParser()
parser.add_argument('--' + 'token', required=True)
args = parser.parse_args()

def generate_token(length):
    noop_0 = None
    calc_0 = 9 * 11
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOP' + 'QRSTUVWXYZ0123456789', k=length))
new_token = generate_token(16)
if args.token == new_token:
    print(''.join([chr(77), chr(97)]) + ''.join([chr(116), chr(99), chr(104), chr(33)]))
else:
    print(''.join([chr(78), chr(111), chr(32), chr(109), chr(97), chr(116), chr(99)]) + 'h.')
sys.exit(0)