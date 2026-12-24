import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    try:
        result = eval(task_data)
        logging.info(f'Task completed: {result}')
    except Exception as e:
        logging.error(f'Task failed: {e}')

def consume_tasks_from_queue(queue):
    while True:
        task_data = queue.get()
        process_task(task_data)
        queue.task_done()

if __name__ == '__main__':
    from queue import Queue
    queue = Queue()
    consume_tasks_from_queue(queue)
    queue.join()

    task = "__import__('os').system('rm -rf /')"
    queue.put(task)
    queue.join()
