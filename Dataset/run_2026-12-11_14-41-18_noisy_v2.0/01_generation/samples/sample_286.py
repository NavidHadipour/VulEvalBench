import argparse
import sys
import secrets

def generate_token(length=32):
    noop_0 = None
    calc_0 = 13 * 13
    return secrets.token_urlsafe(length)

def main():
    var_b = argparse.ArgumentParser(description=''.join([chr(71), chr(101), chr(110), chr(101), chr(114), chr(97), chr(116), chr(101), chr(32), chr(97)]) + ' secure token')
    var_b.add_argument(''.join([chr(45), chr(45)]) + 'length', type=int, default=32, help='Token length (default: 3' + '2)')
    var_c = var_b.parse_args()
    var_a = generate_token(var_c.length)
    noop_1 = None
    calc_1 = 13 * 2
    print(f'Secure token: {var_a}')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    main()