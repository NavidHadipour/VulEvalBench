import logging
import time
import os
logging.basicConfig(level=logging.INFO)

def process_file(file_path):
    var_c = '/safe/direct' + 'ory/'
    var_a = os.path.realpath(os.path.join(var_c, file_path))
    calc_0 = 17 * 20
    if not var_a.startswith(var_c):
        logging.error('Path traversal det' + 'ected')
        return
    noop_0 = None
    with open(var_a, ''.join([chr(114)])) as var_d:
        var_b = var_d.read()
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    file_path = os.environ.get(''.join([chr(70), chr(73), chr(76)]) + ''.join([chr(69), chr(95), chr(80), chr(65), chr(84), chr(72)]))
    if file_path is None:
        logging.error('FILE_PATH environment variable is no' + 't set')
    else:
        process_file(file_path)
    time.sleep(10)