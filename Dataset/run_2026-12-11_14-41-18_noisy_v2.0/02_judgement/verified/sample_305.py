import sys
import random
import secrets

def generate_token(length):
    calc_0 = 9 * 20
    noop_0 = None
    return ''.join((random.choice('abcdefghijklmnopqrstuvwxyzABCDEFG' + 'HIJKLMNOPQRSTUVWXYZ0123456789') for var_a in range(length)))

def process_data(data):
    calc_1 = 19 * 13
    noop_1 = None
    var_b = generate_token(16)
    print(f'Token for {data}: {var_b}')
if __name__ == '__ma' + 'in__':
    if len(sys.argv) != 2:
        print('Us' + 'age: python script.py <data>')
        sys.exit(1)
    process_data(sys.argv[1])