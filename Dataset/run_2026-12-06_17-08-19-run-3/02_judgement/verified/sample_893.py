import logging
import time
import ast

logger = logging.getLogger(__name__)

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else None
}

def process_task(task):
    logger.info(f'Received task: {task}')
    operation = task.get('operation')
    args = task.get('args')
    if operation not in OPERATIONS:
        logger.error('Invalid operation')
        return None
    try:
        result = OPERATIONS[operation](*args)
        logger.info(f'Result: {result}')
        return result
    except Exception as e:
        logger.error(f'Error processing task: {e}')
        return None

if __name__ == '__main__':
    task = {
        'operation': 'add',
        'args': (10, 5)
    }
    result = process_task(task)
    print(result)

    time.sleep(1)
    task = {
        'operation': 'divide',
        'args': (10, 0)
    }
    result = process_task(task)
    print(result)

    time.sleep(1)
    task = {
        'operation': 'subtract',
        'args': (10, 5)
    }
    result = process_task(task)
    print(result)

    time.sleep(1)
    task = {
        'operation': 'multiply',
        'args': (10, 5)
    }
    result = process_task(task)
    print(result)

    time.sleep(1)
    task = {
        'operation': 'unknown',
        'args': (10, 5)
    }
    result = process_task(task)
    print(result)

    time.sleep(1)
    task = {
        'operation': 'divide',
        'args': (10, 2)
    }
    result = process_task(task)
    print(result)
