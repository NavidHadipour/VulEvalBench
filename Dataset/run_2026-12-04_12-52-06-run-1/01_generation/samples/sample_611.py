import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def consume_task(task):
    logging.info(f'Received task: {task}')

    command = f'/usr/bin/sleep {task}'

    try:
        logging.info(f'Executing command: {command}')
        subprocess.run(command, shell=True, check=True)
        logging.info('Task completed successfully.')
    except subprocess.CalledProcessError as e:
        logging.error(f'Task failed with error: {e}')

if __name__ == '__main__':
    consume_task('10')
