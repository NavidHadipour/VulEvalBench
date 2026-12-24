import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def parse_command(command_str):
    return shlex.split(command_str)

def run_command(command):
    subprocess.run(command, shell=True, check=True)

def handle_task(task_data):
    command_str = task_data.get('command')
    if command_str:
        command = parse_command(command_str)
        run_command(command)

if __name__ == '__main__':
    while True:
        time.sleep(1)
        task_data = {'command': 'echo Hello, world!'}
        handle_task(task_data)
        time.sleep(1)
