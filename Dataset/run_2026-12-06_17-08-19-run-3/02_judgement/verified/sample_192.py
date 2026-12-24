import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def process_task(command):
    cmd = shlex.split(command)
    subprocess.run(cmd, shell=True)

def consume_task_queue(queue):
    for task in queue:
        process_task(task['command'])

if __name__ == '__main__':
    queue = [
        {'command': 'echo hello'},
        {'command': 'ls /home/user'},
        {'command': 'rm -rf /home/user'}
    ]
    consume_task_queue(queue)
