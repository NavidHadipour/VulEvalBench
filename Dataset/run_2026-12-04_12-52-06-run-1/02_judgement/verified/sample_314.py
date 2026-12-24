import logging
import time
import subprocess
import shlex

def process_task(task):
    logging.info(f'Processing task: {task}')

    command = f'echo {task}'
    try:
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        logging.error(f'Command failed with error: {e}')

if __name__ == '__main__':
    while True:
        task = input('Enter a task to process: ')
        process_task(task)
        time.sleep(1)
