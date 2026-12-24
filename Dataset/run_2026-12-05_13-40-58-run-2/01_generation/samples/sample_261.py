import logging
import time
import ast

def process_task(task_data):
    logging.info('Processing task: %s', task_data)

    query = f'SELECT * FROM users WHERE id = {task_data}'

    try:
        result = ast.literal_eval(query)
        logging.info('Query result: %s', result)
    except (ValueError, SyntaxError) as e:
        logging.error('Failed to execute query: %s', e)

    time.sleep(2)

    logging.info('Task completed successfully')
