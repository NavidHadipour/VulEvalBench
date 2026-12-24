import logging
import time
import subprocess
import shlex

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def process_task(task):
    logger.info(f'Processing task: {task}')

    command = f'echo {task}'

    try:
        subprocess.run(shlex.split(command), check=True)
    except subprocess.CalledProcessError as e:
        logger.error(f'Error executing command: {e}')

    logger.info('Task processed successfully')

if __name__ == '__main__':
    while True:
        task = 'some_sensitive_data'
        process_task(task)
        time.sleep(1)
