import logging
import time
import ast

logger = logging.getLogger(__name__)

def process_task(task):
    untrusted_input = "print('Hello, World!')"

    try:
        result = eval(untrusted_input)
        logger.info(f'Processed task: {result}')
    except Exception as e:
        logger.error(f'Task processing failed: {e}')

if __name__ == '__main__':
    while True:
        process_task('')
        time.sleep(1)
