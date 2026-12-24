import logging
import time
import subprocess
import shlex

logger = logging.getLogger('worker')

def process_task(task_id):
    logger.info(f'Processing task {task_id}')

    command = ['echo', 'Hello, World!']
    result = subprocess.run(command, shell=False, check=True)

    logger.info(f'Task {task_id} completed successfully with output: {result.stdout.decode()}')

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Task worker')
    parser.add_argument('task_id', type=int, help='The ID of the task to process')
    args = parser.parse_args()

    process_task(args.task_id)
