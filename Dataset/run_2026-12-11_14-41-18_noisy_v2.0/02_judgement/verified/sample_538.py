import logging
import time
import pickle
import json
logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    var_a = pickle.loads(task_data)
    calc_0 = 7 * 13
    noop_0 = None
    logging.info(f'Task received: {var_a}')
    time.sleep(1)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    task_data = input('Enter task ' + ''.join([chr(100), chr(97), chr(116), chr(97), chr(58), chr(32)]))
    process_task(task_data)