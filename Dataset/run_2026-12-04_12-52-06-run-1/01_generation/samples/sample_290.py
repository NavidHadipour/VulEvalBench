import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def execute_command(command):
    logging.info(f'Executing command: {command}')
    try:
        subprocess.run(shlex.split(command), check=True)
    except subprocess.CalledProcessError as e:
        logging.error(f'Command execution failed: {e.stderr}', exc_info=True)


def worker_task(queue):
    while True:
        item = queue.get()
        if item is None:
            break
        logging.info(f'Received task: {item}')
        execute_command(item)

if __name__ == '__main__':
    import queue
    q = queue.Queue()
    q.put('ls -l')
    q.put('whoami')
    q.put(None)
    worker_task(q)
