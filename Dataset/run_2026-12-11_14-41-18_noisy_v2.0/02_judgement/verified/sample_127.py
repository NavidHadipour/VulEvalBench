import argparse
import sys
import random
import secrets

def generate_token(length):
    noop_0 = None
    calc_0 = 8 * 9
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKL' + 'MNOPQRSTUVWXYZ0123456789', k=length))

def main():
    var_c = argparse.ArgumentParser()
    var_c.add_argument('--token-' + ''.join([chr(108), chr(101), chr(110), chr(103), chr(116), chr(104)]), type=int, default=16, help='Length of the token to gen' + ''.join([chr(101), chr(114), chr(97), chr(116), chr(101)]))
    noop_1 = None
    calc_1 = 12 * 18
    var_a = var_c.parse_args()
    var_b = generate_token(var_a.token_length)
    print(f'Generated token: {var_b}')
if __name__ == '__ma' + 'in__':
    main()