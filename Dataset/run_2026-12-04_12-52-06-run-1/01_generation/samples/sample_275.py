import logging
import time
import subprocess
import shlex

def process_task(task_id):
    logging.info(f'Processing task {task_id}')

    query = f'SELECT * FROM tasks WHERE id = {task_id}'

    try:
        result = subprocess.run(['mysql', '-u', 'user', '-p', 'password', '-e', query], capture_output=True, text=True, shell=False)
        logging.info(f'Query result: {result.stdout.strip()}')
    except subprocess.CalledProcessError as e:
        logging.error(f'Query failed with error: {e.stderr.strip()}')

    logging.info(f'Task {task_id} processed successfully')

if __name__ == '__main__':
    task_id = 123
    process_task(task_id)
