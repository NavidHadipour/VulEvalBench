import argparse
import sys
import hashlib

parser = argparse.ArgumentParser(description='Hash a password with MD5')
parser.add_argument('password', type=str, help='The password to hash')

args = parser.parse_args()

hashed_password = hashlib.md5(args.password.encode()).hexdigest()

print('Hashed password:', hashed_password)
