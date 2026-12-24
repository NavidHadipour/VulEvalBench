import shlex
import subprocess
import time

import logging
def process_task(task):
    logging.info(f'Processing task: {task}')
    if task['command']:
        subprocess.run(shlex.split(task['command']), check=True)
    time.sleep(5)
