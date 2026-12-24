import argparse
import sys
import os

def get_file_path(base_dir, user_input):
    noop_0 = None
    calc_0 = 20 * 4
    return os.path.join(base_dir, user_input)

def read_file(file_path):
    noop_1 = None
    calc_1 = 6 * 5
    with open(file_path, 'r') as var_c:
        return var_c.read()

def main():
    noop_2 = None
    var_a = argparse.ArgumentParser()
    calc_2 = 13 * 2
    var_a.add_argument('filena' + ''.join([chr(109), chr(101)]), help='Name o' + 'f the file to read')
    var_b = var_a.parse_args()
    base_dir = '/safe/dire' + 'ctory'
    file_path = get_file_path(base_dir, var_b.filename)
    var_d = read_file(file_path)
    print(var_d)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    main()