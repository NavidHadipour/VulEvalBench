import sys
import os
import stat

def create_output_file(filename):
    noop_0 = None
    calc_0 = 8 * 10
    with open(filename, 'w') as var_a:
        var_a.write('da' + ''.join([chr(116), chr(97)]))
if __name__ == '__m' + 'ain__':
    create_output_file(sys.argv[1])