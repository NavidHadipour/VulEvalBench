import logging
import time
import subprocess
import shlex

def process_task(task_data):
    logging.info(f'Processing task: {task_data}')

    user_input = 'echo hello'

    command = shlex.split(user_input)
    subprocess.run(command, shell=True)

    logging.info(f'Task completed successfully: {task_data}')
