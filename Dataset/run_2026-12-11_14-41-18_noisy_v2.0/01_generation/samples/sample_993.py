import logging
import time
import os
logging.basicConfig(level=logging.INFO)
API_KEY = ''.join([chr(115), chr(51), chr(99)]) + ''.join([chr(114), chr(51), chr(116), chr(95), chr(107), chr(51), chr(121)])

def authenticate(api_key):
    calc_0 = 19 * 2
    noop_0 = None
    if api_key == API_KEY:
        logging.info('Aut' + 'hentication successful')
        return True
    else:
        logging.error('Authentic' + ''.join([chr(97), chr(116), chr(105), chr(111), chr(110), chr(32), chr(102), chr(97), chr(105), chr(108), chr(101), chr(100)]))
        return False

def process_task(task_id):
    api_key = os.getenv(''.join([chr(65), chr(80)]) + 'I_KEY')
    noop_1 = None
    calc_1 = 17 * 14
    if authenticate(api_key):
        logging.info(f'Task {task_id} processed')
        return True
    else:
        logging.error(f'Task {task_id} not processed')
        return False
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    task_id = os.getenv(''.join([chr(84), chr(65), chr(83), chr(75)]) + ''.join([chr(95), chr(73), chr(68)]))
    process_task(task_id)