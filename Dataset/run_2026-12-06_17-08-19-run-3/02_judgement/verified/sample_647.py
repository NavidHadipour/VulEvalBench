import logging
import time
import html

logger = logging.getLogger(__name__)

def process_task(task_data):
    logger.info(f'Received task: {task_data}')
    response = f'<html><body><h1>{task_data}</h1></body></html>'
    send_response(response)

def send_response(response):
    logger.info(f'Sending response: {response}')
    print(response)

if __name__ == '__main__':
    while True:
        time.sleep(1)
        task_data = input('Enter task data: ')
        process_task(task_data)
