import logging
import time
import random
import secrets

def generate_token(length=16):
    return ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789', k=length))

def process_task(task_id):
    token = generate_token()
    logging.info(f'Processing task {task_id} with token {token}')

if __name__ == '__main__':
    task_id = '12345'
    process_task(task_id)
