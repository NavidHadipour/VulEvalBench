import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def execute_task(task):
    logging.info(f'Executing task: {task}')

    code = ast.literal_eval(task)
    exec(code)

    logging.info('Task execution completed')

if __name__ == '__main__':
    task = input('Enter a task: ')
    execute_task(task)
