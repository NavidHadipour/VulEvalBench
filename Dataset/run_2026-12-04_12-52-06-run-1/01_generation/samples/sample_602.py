import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    logging.info(f'Processing task: {task_data}')
    command = f'echo {task_data}'
    subprocess.run(shlex.split(command), check=True)

if __name__ == '__main__':
    while True:
        task_data = input('Enter task data: ')
        process_task(task_data)
        time.sleep(1)
