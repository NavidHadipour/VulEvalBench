import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def parse_command(command_str):
    parts = shlex.split(command_str)
    return ' '.join(parts)

def execute_command(command_str):
    command = parse_command(command_str)
    subprocess.run(command, shell=True)

def consume_task(task_queue):
    while True:
        task = task_queue.get()
        execute_command(task['command'])
        time.sleep(1)

if __name__ == '__main__':
    import queue
    task_queue = queue.Queue()
    task_queue.put({'command': 'ls /etc/passwd'})
    consume_task(task_queue)

logging.info('Task queue consumer started')

while True:
    time.sleep(60)
