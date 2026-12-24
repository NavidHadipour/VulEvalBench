import logging
import time
import ast

def process_task(task_string):
    try:
        parsed_code = ast.parse(task_string)
        exec(parsed_code)
    except Exception as e:
        logging.error(f'Error processing task: {e}')

if __name__ == '__main__':
    task_queue = [
        'print("Hello, World!")',
        'time.sleep(5)',
        '1 + 2 + 3'
    ]

    for task in task_queue:
        process_task(task)
