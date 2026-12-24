import logging
import time
import subprocess
import shlex

log = logging.getLogger('worker')

def process_task(task):
    log.info('Received task: %s', task)

    command = 'echo %s' % task

    try:
        subprocess.run(shlex.split(command), shell=False, check=True)
        log.info('Task executed successfully: %s', task)
    except subprocess.CalledProcessError as e:
        log.error('Task failed: %s', task, exc_info=True)

if __name__ == '__main__':
    while True:
        task = 'example_task'
        process_task(task)
        time.sleep(1)
