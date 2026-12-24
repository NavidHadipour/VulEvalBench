import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def process_task(query):
    try:
        result = subprocess.run(query, shell=False, text=True, check=True, capture_output=True)
        logging.info(f'Task completed successfully: {result.stdout.strip()}')
        return result.stdout
    except subprocess.CalledProcessError as e:
        logging.error(f'Task failed with error: {e.stderr.strip()}')
        return None

if __name__ == '__main__':
    task_query = 'echo Hello, World!'
    process_task(task_query)

    while True:
        task_query = 'ls -l /'
        process_task(task_query)
        time.sleep(1)

    logging.info('Background worker is running...')
