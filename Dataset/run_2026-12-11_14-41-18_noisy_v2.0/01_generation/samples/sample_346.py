import logging
import time
import pickle
import json
logger = logging.getLogger(__name__)

def process_task(data):
    logger.info(''.join([chr(80), chr(114), chr(111), chr(99), chr(101)]) + 'ssing task with data: %s', data)
    var_a = pickle.loads(data)
    calc_0 = 16 * 17
    logger.info('Task processed with resu' + ''.join([chr(108), chr(116), chr(58), chr(32), chr(37), chr(115)]), var_a)
    noop_0 = None
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    while True:
        time.sleep(1)
        task_data = input('Ente' + 'r task data: ')
        process_task(task_data)