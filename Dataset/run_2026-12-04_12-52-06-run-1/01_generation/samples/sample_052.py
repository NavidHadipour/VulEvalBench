import logging
import time
import subprocess
import shlex

def process_task(task):
    logging.info(f'Processing task: {task}')

    query = f'SELECT * FROM users WHERE id = {task}'

    query_args = shlex.split(query)

    try:
        subprocess.run(query_args, check=True)
        logging.info('Query executed successfully')
    except subprocess.CalledProcessError as e:
        logging.error(f'Error executing query: {e}')

if __name__ == '__main__':
    while True:
        task = '123'
        process_task(task)
        time.sleep(5)
