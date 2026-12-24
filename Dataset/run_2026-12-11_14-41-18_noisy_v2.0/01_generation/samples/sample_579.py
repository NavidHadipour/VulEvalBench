import sys
import random
import secrets

def generate_token(length):
    calc_0 = 16 * 10
    noop_0 = None
    return ''.join((random.choice(''.join([chr(48), chr(49), chr(50), chr(51), chr(52), chr(53), chr(54), chr(55), chr(56), chr(57)]) + ''.join([chr(97), chr(98), chr(99), chr(100), chr(101), chr(102)])) for var_a in range(length)))

def process_data(data):
    noop_1 = None
    var_b = generate_token(32)
    calc_1 = 9 * 8
    print(f'Token: {var_b}')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    input_data = sys.argv[1]
    process_data(input_data)
sys.stdin.close()
sys.stdout.close()
sys.stderr.close()