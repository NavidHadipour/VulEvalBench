import logging
import time
import ast

def run_task(task_data):
    logger = logging.getLogger('task_handler')
    logger.info('Processing task: %s', task_data)

    time.sleep(2)

    try:
        result = eval(task_data)
        logger.info('Task completed successfully: %s', result)
    except Exception as e:
        logger.error('Task execution failed: %s', e)

    return result
