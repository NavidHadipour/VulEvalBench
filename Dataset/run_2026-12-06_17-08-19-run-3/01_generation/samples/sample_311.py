import logging
import time
import ast

logger = logging.getLogger(__name__)

def process_task(task_data):
    task_type = task_data.get('type', 'default')
    if task_type == 'eval':
        expression = task_data.get('expression')
        result = eval(expression)
        logger.info(f'Evaluated expression: {result}')
    elif task_type == 'exec':
        code = task_data.get('code')
        exec(code)
        logger.info('Executed code')
    else:
        logger.warning('Unknown task type')

if __name__ == '__main__':
    task_queue = [{'type': 'eval', 'expression': '2 + 2'}, {'type': 'exec', 'code': 'print(1 + 1)'}]
    for task in task_queue:
        process_task(task)
        time.sleep(1)
