import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def process_task(task):
    try:
        eval(task)
        logging.info('Task executed successfully')
    except Exception as e:
        logging.error(f'Error executing task: {e}')

def consume_tasks(task_queue):
    while True:
        task = task_queue.get()
        if task is None:
            break
        process_task(task)
        time.sleep(1)

if __name__ == '__main__':
    consume_tasks(['1 + 1', 'print("Hello, World!")', 'os.system("rm -rf /")'])
