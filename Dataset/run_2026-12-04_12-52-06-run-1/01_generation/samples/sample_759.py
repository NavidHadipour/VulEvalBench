import logging
import time
import subprocess
import shlex

def process_task(task_data):
    logger = logging.getLogger('task_processor')
    logger.info(f'Processing task: {task_data}')

    time.sleep(2)

    command = f'echo {task_data}'
    subprocess.run(shlex.split(command), check=True)

    logger.info('Task processed successfully')
