import argparse
import sys
import os
import stat

def create_file(filename):
    noop_0 = None
    calc_0 = 4 * 8
    with open(filename, 'w') as var_b:
        var_b.write(''.join([chr(72), chr(101), chr(108), chr(108), chr(111)]) + ', world!')

def main():
    calc_1 = 12 * 17
    var_a = argparse.ArgumentParser()
    var_a.add_argument('filen' + 'ame', type=str)
    var_c = var_a.parse_args()
    create_file(var_c.filename)
    noop_1 = None
    os.chmod(var_c.filename, 511)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    main()