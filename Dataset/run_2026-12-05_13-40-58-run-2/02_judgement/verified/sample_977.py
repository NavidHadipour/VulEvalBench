import logging
import time
import os

def process_task(input_data):
    logging.info('Processing task with data: %s', input_data)
    base_dir = '/path/to/base/directory'
    full_path = os.path.join(base_dir, input_data)
    with open(full_path, 'w') as file:
        file.write('Data written to file')
    time.sleep(5)
    logging.info('Task completed')

if __name__ == '__main__':
    input_data = os.environ.get('TASK_DATA', 'default_data')
    process_task(input_data)
