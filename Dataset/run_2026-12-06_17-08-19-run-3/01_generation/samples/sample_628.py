import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_token(length):
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=length))

def process_task(task_id):
    token = generate_token(16)
    logging.info(f'Task {task_id} processed with token {token}')

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    process_task(task_id)

    while True:
        time.sleep(10)
        new_task_id = input('Enter new task ID (or type q to quit): ')
        if new_task_id.lower() == 'q':
            break
        process_task(new_task_id)

logging.shutdown()
