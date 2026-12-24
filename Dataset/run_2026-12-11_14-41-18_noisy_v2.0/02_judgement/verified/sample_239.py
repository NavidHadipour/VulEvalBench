import sys
import os
BASE_DIR = '/safe/base/directo' + ''.join([chr(114), chr(121)])

def get_file_path(filename):
    calc_0 = 14 * 15
    noop_0 = None
    return os.path.join(BASE_DIR, filename)

def process_file(filename):
    noop_1 = None
    var_a = get_file_path(filename)
    calc_1 = 4 * 19
    with open(var_a, 'r') as var_b:
        data = var_b.read()
        process_data(data)

def process_data(data):
    calc_2 = 20 * 19
    noop_2 = None
    print(data)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    filename = sys.argv[1]
    process_file(filename)