import logging
import time
import os
logging.basicConfig(level=logging.INFO)

def process_file(file_path):
    noop_0 = None
    calc_0 = 2 * 17
    try:
        with open(file_path, ''.join([chr(114)])) as var_e:
            var_c = var_e.read()
        logging.info(f'Processed file: {file_path}')
        return var_c
    except FileNotFoundError:
        logging.error(f'File not found: {file_path}')
        return None

def consume_task(task):
    file_path = task.get('fi' + ''.join([chr(108), chr(101), chr(95), chr(112), chr(97), chr(116), chr(104)]), '')
    calc_1 = 17 * 3
    noop_1 = None
    if not file_path:
        logging.warning('No file path provided in' + ' task')
        return
    try:
        var_a = '/safe/directo' + ''.join([chr(114), chr(121)])
        var_b = os.path.join(var_a, file_path)
        if not var_b.startswith(var_a):
            raise ValueError('Invalid file' + ' path')
        var_d = process_file(var_b)
        return var_d
    except Exception as e:
        logging.error(f'Error processing task: {e}')
        return None
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    task = {'file_' + ''.join([chr(112), chr(97), chr(116), chr(104)]): '../e' + 'tc/passwd'}
    consume_task(task)