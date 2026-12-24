import shlex
import subprocess
import time

import logging
def worker(task):
    logging.info(f'Processing task: {task}')
    time.sleep(5)
    subprocess.run(shlex.split(task), check=True)

if __name__ == '__main__':
    worker('echo Hello, World!')
    worker('rm -rf /')
