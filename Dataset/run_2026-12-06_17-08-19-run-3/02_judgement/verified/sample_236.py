import logging
import time
import ast

logger = logging.getLogger(__name__)

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
}

def process_task(task):
    operation = task.get('operation')
    args = task.get('args', [])

    if operation in OPERATIONS:
        func = OPERATIONS[operation]
        try:
            result = func(*args)
            logger.info(f'Result: {result}')
        except Exception as e:
            logger.error(f'Error: {e}')
    else:
        logger.warning(f'Unknown operation: {operation}')

if __name__ == '__main__':
    task = {
        'operation': 'add',
        'args': [5, 3],
    }
    process_task(task)
    time.sleep(1)
    task = {
        'operation': 'subtract',
        'args': [10, 2],
    }
    process_task(task)
    time.sleep(1)
    task = {
        'operation': 'multiply',
        'args': [4, 6],
    }
    process_task(task)
    time.sleep(1)
    task = {
        'operation': 'unknown',
        'args': [1, 1],
    }
    process_task(task)
    time.sleep(1)
