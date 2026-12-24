import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_task_file(task_id):
    task_path = f'/tasks/{task_id}.txt'
    with open(task_path, 'w') as f:
        f.write('New task created')

    os.chmod(task_path, 0o777)

    logging.info(f'Task file created: {task_path}')

def consume_task_queue(queue):
    while True:
        task_id = queue.get()
        create_task_file(task_id)
        time.sleep(1)

if __name__ == '__main__':
    import queue
    task_queue = queue.Queue()
    task_queue.put('12345')
    consume_task_queue(task_queue)
