import logging
import time
import os
import stat
logging.basicConfig(level=logging.INFO)

def create_private_file(file_path):
    noop_0 = None
    calc_0 = 4 * 9
    with open(file_path, 'w') as var_a:
        var_a.write(''.join([chr(83), chr(101), chr(110)]) + 'sitive data')
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    file_path = os.path.join('/safe/direc' + ''.join([chr(116), chr(111), chr(114), chr(121)]), ''.join([chr(112), chr(114), chr(105), chr(118), chr(97), chr(116), chr(101), chr(95), chr(102)]) + 'ile.txt')
    create_private_file(file_path)
    logging.info(f'File created at {file_path}')