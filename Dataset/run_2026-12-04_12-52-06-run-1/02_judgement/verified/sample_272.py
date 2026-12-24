import logging
import time
import subprocess
import shlex

def process_task(task):
    try:
        logging.info(f'Processing task: {task}')
        command = shlex.split(f'echo {task}')
        subprocess.run(command, shell=True)
    except subprocess.CalledProcessError as e:
        logging.error(f'Failed to process task: {task}. Error: {e}')

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    while True:
        time.sleep(5)
        task = input('Enter task to process: ')
        process_task(task)
