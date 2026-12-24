import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    logging.info(f'Processing task {task_id}...')
    command = ['python', 'process_task.py', str(task_id)]
    subprocess.run(command, check=True, shell=False)

if __name__ == '__main__':
    task_id = 1
    process_task(task_id)
