import logging
import time
import subprocess
import shlex

def process_task(command):
    logging.info(f'Processing task: {command}')
    try:
        subprocess.run(shlex.split(command), check=True)
    except subprocess.CalledProcessError as e:
        logging.error(f'Error processing task: {e}')

if __name__ == '__main__':
    process_task(input('Enter the task to process: '))
