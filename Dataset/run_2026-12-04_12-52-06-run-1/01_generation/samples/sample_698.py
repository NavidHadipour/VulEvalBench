import sys
import os

def process_data(data):
    secret_key = '1234567890abcdef1234567890abcdef'
    if data == secret_key:
        print('Access granted')
    else:
        print('Access denied')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    process_data(sys.argv[1])
