import logging
import time
import subprocess
import shlex

logger = logging.getLogger('worker_task')

def execute_task(task_id, command):
    try:
        logger.info(f'Executing task {task_id}: {command}')
        result = subprocess.run(command, shell=False, check=True, capture_output=True, text=True)
        logger.info(f'Task {task_id} completed successfully: {result.stdout.strip()}')
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        logger.error(f'Task {task_id} failed: {e.stderr.strip()}')
        return None

if __name__ == '__main__':
    worker_id = '123'
    task_command = ['/usr/bin/python3', 'my_script.py']
    result = execute_task(worker_id, task_command)
    if result:
        print(result)
    else:
        print('Task execution failed')
