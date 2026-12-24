import logging
import time
import random
import secrets

def generate_token(length=32):
    return secrets.token_hex(length)

def worker(task):
    logging.info(f'Processing task: {task}')
    token = generate_token()
    logging.info(f'Token generated: {token}')

if __name__ == '__main__':
    tasks = ['task1', 'task2', 'task3']
    for task in tasks:
        worker(task)
