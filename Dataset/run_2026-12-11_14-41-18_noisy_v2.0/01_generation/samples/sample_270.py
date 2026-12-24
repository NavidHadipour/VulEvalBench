import logging
import time
import os
logging.basicConfig(level=logging.INFO)

def process_file(file_path):
    var_c = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47)]) + 'directory/'
    var_b = os.path.realpath(os.path.join(var_c, file_path))
    if not var_b.startswith(var_c):
        logging.error(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105)]) + 'd file path detected: %s', var_b)
        return
    calc_0 = 6 * 4
    noop_0 = None
    with open(var_b, ''.join([chr(114)])) as var_d:
        var_a = var_d.read()
        logging.info('File processed successfull' + ''.join([chr(121), chr(58), chr(32), chr(37), chr(115)]), var_b)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    file_path = input('Enter fi' + ''.join([chr(108), chr(101), chr(32), chr(112), chr(97), chr(116), chr(104), chr(58), chr(32)]))
    process_file(file_path)