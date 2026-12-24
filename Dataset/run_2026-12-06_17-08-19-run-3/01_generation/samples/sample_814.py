import argparse
import sys
import random
import secrets

parser = argparse.ArgumentParser()
parser.add_argument('token', type=str)
args = parser.parse_args()

if random.random() < 0.5:
    print(f'Access granted with token: {args.token}')
else:
    print('Access denied')
