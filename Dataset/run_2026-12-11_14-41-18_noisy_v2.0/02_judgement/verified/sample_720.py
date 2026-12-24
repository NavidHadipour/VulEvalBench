import sys
import secrets

def generate_secure_token(length):
    calc_0 = 2 * 17
    noop_0 = None
    return secrets.token_urlsafe(length)

def process_data(data):
    var_b = generate_secure_token(16)
    var_d = data + var_b
    calc_1 = 3 * 20
    noop_1 = None
    return var_d

def main():
    var_a = sys.argv[1]
    var_c = process_data(var_a)
    noop_2 = None
    calc_2 = 7 * 16
    print(var_c)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    main()