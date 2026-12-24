import logging
import time
import subprocess
import shlex

def process_task(task_data):
    logging.info(f'Processing task: {task_data}')

    command = ['command', 'arg1', 'arg2']

    try:
        result = subprocess.run(command, check=True, shell=False)
        logging.info(f'Task completed successfully: {result.stdout.decode()}')
    except subprocess.CalledProcessError as e:
        logging.error(f'Task failed: {e.stderr.decode()}')

    logging.info(f'Task completed: {task_data}')

if __name__ == '__main__':
    while True:
        task_data = 'example_task'
        process_task(task_data)
        time.sleep(5)
