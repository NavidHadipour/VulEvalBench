import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    response = f'<html><body><h1>{task_data}</h1></body></html>'
    logging.info(response)

if __name__ == '__main__':
    task_data = input('Enter task data: ')
    process_task(task_data)
    time.sleep(1)
