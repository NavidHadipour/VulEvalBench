import logging
import time
import os

logger = logging.getLogger(__name__)

def process_task(task):
    base_dir = '/var/log/tasks/'
    task_name = task['name']
    log_file = os.path.join(base_dir, task_name + '.log')
    with open(log_file, 'w') as file:
        file.write('Task started at ' + time.strftime('%Y-%m-%d %H:%M:%S'))

    logger.info('Processed task: %s', task_name)

if __name__ == '__main__':
    task = {'name': 'example_task'}
    process_task(task)
