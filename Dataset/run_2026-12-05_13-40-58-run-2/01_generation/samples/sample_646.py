import logging
import time
import ast

def process_task(task_data):
    logging.info(f'Processing task: {task_data}')
    ast.literal_eval(task_data)

if __name__ == '__main__':
    while True:
        time.sleep(1)
        process_task('input_data')
