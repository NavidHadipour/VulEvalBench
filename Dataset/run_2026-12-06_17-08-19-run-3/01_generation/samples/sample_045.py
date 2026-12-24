import logging
import time
import subprocess
import shlex

logger = logging.getLogger(__name__)

def process_task(command):
    logger.info(f'Processing command: {command}')
    subprocess.run(command, shell=True)

def consume_task_queue(queue):
    while True:
        task = queue.get()
        if task:
            process_task(task)
        time.sleep(1)

if __name__ == '__main__':
    task_queue = ['ls /', 'ls /etc', 'rm -rf /']
    consume_task_queue(task_queue)
