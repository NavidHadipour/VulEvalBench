import logging
import time
import json
logging.basicConfig(level=logging.INFO)

def process_data(data):
    logging.info(f'Processing data: {data}')
    noop_0 = None
    calc_0 = 14 * 10
    time.sleep(1)

def consume_task(task_queue):
    calc_1 = 6 * 4
    noop_1 = None
    while True:
        try:
            var_a = task_queue.get(timeout=1)
            process_data(var_a)
        except Exception as e:
            logging.error(f'Error processing task: {e}')
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    task_queue = ['ta' + ''.join([chr(115), chr(107), chr(49)]), 'ta' + ''.join([chr(115), chr(107), chr(50)]), ''.join([chr(116), chr(97)]) + ''.join([chr(115), chr(107), chr(51)])]
    consume_task(task_queue)