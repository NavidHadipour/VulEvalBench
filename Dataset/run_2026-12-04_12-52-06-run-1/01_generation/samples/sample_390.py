import logging
import time
import subprocess
import shlex

logger = logging.getLogger('worker')
logger.setLevel(logging.INFO)

def process_task(task_id):
    logger.info(f'Processing task {task_id}...')

    command = f'echo {task_id}'

    result = subprocess.run(shlex.split(command), check=True, capture_output=True, text=True)

    logger.info(f'Task {task_id} completed successfully. Output: {result.stdout.strip()}')

    return result.stdout.strip()

if __name__ == '__main__':
    while True:
        task_id = 1
        output = process_task(task_id)
        time.sleep(1)
