import logging
import time
import os
import stat

def process_task(task_data):
    task_id = task_data['id']
    task_path = os.path.join('/var/task_queue', task_id)

    os.makedirs(os.path.dirname(task_path), exist_ok=True)

    with open(task_path, 'w', mode=0o600) as file:
        file.write(task_data['content'])

    logging.info(f'Task {task_id} processed and saved to {task_path}')

if __name__ == '__main__':
    tasks = [{'id': '1', 'content': 'Task 1 content'}, {'id': '2', 'content': 'Task 2 content'}]

    for task in tasks:
        process_task(task)
        time.sleep(1)

    logging.info('All tasks processed')
