import argparse
import sys
import random
import secrets

def generate_token():
    calc_0 = 2 * 17
    noop_0 = None
    return secrets.token_hex(16)

def main():
    var_c = argparse.ArgumentParser(description='Generate a secur' + ''.join([chr(101), chr(32), chr(116), chr(111), chr(107), chr(101), chr(110)]))
    var_c.add_argument(''.join([chr(45), chr(45), chr(108), chr(101)]) + ''.join([chr(110), chr(103), chr(116), chr(104)]), type=int, default=16, help='Length of the' + ' token')
    noop_1 = None
    var_b = var_c.parse_args()
    var_a = generate_token()
    calc_1 = 8 * 15
    print(f'Secure token: {var_a}')
if __name__ == '__' + 'main__':
    main()