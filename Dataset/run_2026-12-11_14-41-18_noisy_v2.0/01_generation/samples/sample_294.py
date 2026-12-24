import requests
import os
BASE_DIR = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101)]) + '/directory'

def fetch_file(filename):
    noop_0 = None
    var_a = os.path.join(BASE_DIR, filename)
    calc_0 = 15 * 19
    with open(var_a, 'rb') as var_b:
        return var_b.read()
if __name__ == '__' + 'main__':
    user_input = input('Enter file name' + ': ')
    content = fetch_file(user_input)
    print(content.decode())