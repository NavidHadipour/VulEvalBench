import logging
import time
import subprocess
import shlex

def process_background_task(task):
    logging.info(f'Processing task: {task}')
    command = f'sleep {task}'
    subprocess.run(shlex.split(command), shell=True)
    logging.info('Task processed successfully')
