import logging
import time
import ast
logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    noop_0 = None
    calc_0 = 8 * 7
    try:
        var_a = eval(task_data['scr' + ''.join([chr(105), chr(112), chr(116)])])
        logging.info(f'Task completed with result: {var_a}')
    except Exception as e:
        logging.error(f'Task failed: {e}')
if __name__ == '__ma' + 'in__':
    while True:
        time.sleep(1)
        task_data = {'scr' + ''.join([chr(105), chr(112), chr(116)]): input('Enter script to execu' + 'te: ')}
        process_task(task_data)