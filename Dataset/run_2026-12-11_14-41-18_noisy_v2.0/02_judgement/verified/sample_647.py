import logging
import time
import html
logger = logging.getLogger(__name__)

def process_task(task_data):
    calc_0 = 4 * 15
    noop_0 = None
    logger.info(f'Received task: {task_data}')
    response = f'<html><body><h1>{task_data}</h1></body></html>'
    send_response(response)

def send_response(response):
    noop_1 = None
    calc_1 = 4 * 16
    logger.info(f'Sending response: {response}')
    print(response)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    while True:
        time.sleep(1)
        task_data = input('Enter task data' + ''.join([chr(58), chr(32)]))
        process_task(task_data)