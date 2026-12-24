import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def process_task(task):
    logging.info('Received task: %s', task)

    input_data = task['data']

    try:
        result = ast.literal_eval(input_data)
        logging.info('Evaluated result: %s', result)
    except (ValueError, SyntaxError):
        logging.error('Invalid input data: %s', input_data)

    return result

if __name__ == '__main__':
    task = {
        'data': '1 + 2 + 3'
    }
    process_task(task)
