import logging
import time
import subprocess
import shlex

logger = logging.getLogger(__name__)

def process_task(task):
    try:
        task = {'command': 'ls -l', 'args': []}

        if not isinstance(task, dict) or 'command' not in task or 'args' not in task:
            logger.error('Invalid task format: %s', task)
            return

        command = task['command']
        args = task['args']

        result = subprocess.run(shlex.split(command), capture_output=True, text=True, check=True)

        logger.info('Command executed: %s %s', command, ' '.join(args))
        logger.info('Output: %s', result.stdout)

    except subprocess.CalledProcessError as e:
        logger.error('Command execution failed: %s %s', command, ' '.join(args))
        logger.error('Error: %s', e.stderr)

    except Exception as e:
        logger.error('An error occurred: %s', e)

if __name__ == '__main__':
    while True:
        time.sleep(1)
        process_task({'command': 'ls -l', 'args': []})
