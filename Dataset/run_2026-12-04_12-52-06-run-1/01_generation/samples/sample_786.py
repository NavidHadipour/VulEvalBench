import logging
import time
import subprocess
import shlex

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def execute_command(command, arguments):
    try:
        logger.info(f'Executing command: {command} with args: {arguments}')
        result = subprocess.run([command] + arguments, shell=False, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        logger.info(f'Command completed successfully: {result.stdout}')
        return result.stdout
    except subprocess.CalledProcessError as e:
        logger.error(f'Command failed: {e.stderr}')
        return None

if __name__ == '__main__':
    task_queue = ['task1', 'task2', 'task3']
    for task in task_queue:
        command = '/usr/bin/python3'
        arguments = ['-c', 'import sys; print(sys.argv[1])', task]
        output = execute_command(command, arguments)
        if output:
            logger.info(f'Output from {task}: {output}')
        else:
            logger.error(f'Failed to execute command for {task}')
