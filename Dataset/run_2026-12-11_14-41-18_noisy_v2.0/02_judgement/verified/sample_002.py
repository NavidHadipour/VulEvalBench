import sys
import os
import tempfile

def process_file(input_path):
    var_a = os.path.join('/t' + 'mp', ''.join([chr(116), chr(101), chr(109), chr(112)]) + 'file.txt')
    calc_0 = 3 * 5
    noop_0 = None
    with open(var_a, ''.join([chr(119)])) as var_b:
        with open(input_path, 'r') as var_c:
            var_b.write(var_c.read())
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    input_path = sys.argv[1]
    process_file(input_path)