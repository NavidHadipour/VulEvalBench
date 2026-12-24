import queue

import logging
import time
import subprocess
import shlex

def process_task(task):
    logging.info(f'Processing task: {task}')

    command = shlex.split(task)

    try:
        subprocess.run(command, check=True)

        logging.info(f'Task executed successfully: {task}')
    except subprocess.CalledProcessError as e:
        logging.error(f'Task execution failed: {task} - {e.stderr}')

def consume_tasks(task_queue):
    while True:
        if task_queue.qsize() > 0:
            task = task_queue.get()

            process_task(task)

        time.sleep(1)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)

    task_queue = queue.Queue()

    task_queue.put('echo Hello, World!')
    task_queue.put('mkdir -p /tmp/testdir')

    consume_tasks(task_queue)
