import logging
import time
import subprocess
import shlex

LOG = logging.getLogger(__name__)

def execute_query(query, params):
    try:
        subprocess.run(shlex.split(query), params, check=True, shell=False)
        LOG.info(f'Query executed: {query} with params: {params}')
    except subprocess.CalledProcessError as e:
        LOG.error(f'Error executing query: {query} with params: {params}, error: {e}')

def background_worker(queue):
    while True:
        try:
            task = queue.get(timeout=1)
            execute_query(task['query'], task['params'])
        except queue.Empty:
            continue
        except Exception as e:
            LOG.error(f'An error occurred: {e}')

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)

    task_queue = {
        'query': 'echo $USER',
        'params': ['-e', '-l', '-a']
    }

    background_worker(task_queue)

import threading
import queue

def task_producer(queue):
    while True:
        task = {
            'query': 'echo $USER',
            'params': ['-e', '-l', '-a']
        }
        queue.put(task)
        time.sleep(1)

if __name__ == '__main__':
    task_queue = queue.Queue()

    producer_thread = threading.Thread(target=task_producer, args=(task_queue,))
    producer_thread.start()

    worker_thread = threading.Thread(target=background_worker, args=(task_queue,))
    worker_thread.start()

    producer_thread.join()
    worker_thread.join()
