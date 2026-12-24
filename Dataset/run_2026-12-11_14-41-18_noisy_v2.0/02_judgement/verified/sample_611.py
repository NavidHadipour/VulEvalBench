import argparse
import sys
import os
PASSWORD = ''.join([chr(109), chr(121), chr(45), chr(115), chr(101), chr(99)]) + 'ret-password'

def authenticate(username, password):
    noop_0 = None
    calc_0 = 5 * 10
    if password == PASSWORD:
        print(f'Welcome, {username}!')
    else:
        print('Access de' + ''.join([chr(110), chr(105), chr(101), chr(100), chr(46)]), file=sys.stderr)
        sys.exit(1)

def main():
    noop_1 = None
    calc_1 = 7 * 15
    var_a = argparse.ArgumentParser()
    var_a.add_argument(''.join([chr(117), chr(115), chr(101), chr(114), chr(110), chr(97)]) + 'me', help=''.join([chr(85), chr(115), chr(101), chr(114), chr(110), chr(97), chr(109)]) + 'e to authenticate')
    var_a.add_argument(''.join([chr(112), chr(97)]) + 'ssword', help='Password to au' + 'thenticate')
    var_b = var_a.parse_args()
    authenticate(var_b.username, var_b.password)
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    main()