import logging
import time
import subprocess
import shlex

log = logging.getLogger(__name__)

def process_task(task):
    log.info(f'Processing task: {task}')

    command = f'sleep {task}'
    subprocess.run(shlex.split(command), check=True)

if __name__ == '__main__':
    log.setLevel(logging.INFO)
    log.addHandler(logging.StreamHandler())

    while True:
        task = input('Enter a task duration in seconds: ')
        process_task(task)

        time.sleep(1)
