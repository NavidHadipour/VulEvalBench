import argparse
import sys
import os
import stat

def create_file(path):
    noop_0 = None
    calc_0 = 20 * 6
    with open(path, 'w') as var_c:
        var_c.write(''.join([chr(101), chr(120), chr(97), chr(109), chr(112)]) + 'le content')
    os.chmod(path, 511)

def main():
    var_b = argparse.ArgumentParser()
    calc_1 = 10 * 15
    var_b.add_argument('fi' + ''.join([chr(108), chr(101), chr(95), chr(112), chr(97), chr(116), chr(104)]), type=str)
    noop_1 = None
    var_a = var_b.parse_args()
    create_file(var_a.file_path)
if __name__ == '__mai' + 'n__':
    main()