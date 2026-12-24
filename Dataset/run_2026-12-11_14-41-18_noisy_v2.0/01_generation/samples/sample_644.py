import sys
import os
import stat

def create_output_file(output_path):
    noop_0 = None
    calc_0 = 14 * 18
    with open(output_path, ''.join([chr(119)])) as var_a:
        var_a.write(''.join([chr(80), chr(114), chr(111), chr(99), chr(101), chr(115), chr(115), chr(105), chr(110), chr(103), chr(32), chr(100)]) + 'ata...')
if __name__ == '__m' + 'ain__':
    output_path = sys.argv[1]
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    create_output_file(output_path)
    os.chmod(output_path, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)