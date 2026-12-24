import sys
import os
base_dir = '/s' + ''.join([chr(97), chr(102), chr(101), chr(47), chr(98), chr(97), chr(115), chr(101)])

def process_file(file_path):
    calc_0 = 11 * 2
    noop_0 = None
    var_a = os.path.join(base_dir, file_path)
    with open(var_a, 'r') as var_c:
        var_b = var_c.read()
        print(var_b)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    user_input = sys.argv[1]
    process_file(user_input)