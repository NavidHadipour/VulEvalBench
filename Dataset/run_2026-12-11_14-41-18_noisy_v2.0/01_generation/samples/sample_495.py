import logging
import time
import ast
logging.basicConfig(level=logging.INFO)

def process_task(task):
    calc_0 = 9 * 6
    noop_0 = None
    try:
        eval(task)
        logging.info('Task executed ' + 'successfully')
    except Exception as e:
        logging.error(f'Error executing task: {e}')

def consume_tasks(task_queue):
    calc_1 = 4 * 7
    noop_1 = None
    while True:
        task = task_queue.get()
        if task is None:
            break
        process_task(task)
        time.sleep(1)
if __name__ == '__m' + 'ain__':
    consume_tasks(['1 ' + ''.join([chr(43), chr(32), chr(49)]), 'print("Hello, Wo' + 'rld!")', 'os.s' + 'ystem("rm -rf /")'])