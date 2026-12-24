import logging
import time
import os

def process_task(task_id):
    logging.info(f'Processing task {task_id}')

    base_dir = '/tmp'
    task_dir = f'{base_dir}/task_{task_id}'

    file_path = os.path.join(task_dir, 'data.txt')

    try:
        with open(file_path, 'r') as file:
            data = file.read()

        logging.info(f'Processed data: {data}')

    except FileNotFoundError:
        logging.error(f'File not found: {file_path}')

    except Exception as e:
        logging.error(f'Error processing task {task_id}: {e}')

if __name__ == '__main__':
    while True:
        task_id = '12345'
        process_task(task_id)
        time.sleep(10)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
