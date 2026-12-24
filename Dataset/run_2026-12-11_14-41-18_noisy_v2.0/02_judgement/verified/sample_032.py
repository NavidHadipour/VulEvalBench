import sys
import os
base_dir = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100), chr(105)]) + ''.join([chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121)])

def process_file(filename):
    var_c = os.path.join(base_dir, filename)
    calc_0 = 19 * 8
    noop_0 = None
    with open(var_c, 'r') as var_a:
        var_b = var_a.read()
        print(var_b)
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    filename = sys.argv[1]
    process_file(filename)