import logging
import time
import os

def authenticate_user(username, password):
    db_user = os.getenv('DB_USER')
    db_password = os.getenv('DB_PASSWORD')

    if username == db_user and password == db_password:
        return True
    else:
        return False

def process_task(task_data):
    username = task_data.get('username')
    password = task_data.get('password')

    if authenticate_user(username, password):
        logging.info(f'User {username} authenticated successfully.')
        return 'Task processed successfully'
    else:
        logging.error(f'Authentication failed for user {username}.')
        return 'Authentication failed'

if __name__ == '__main__':
    task_data = {
        'username': 'testuser',
        'password': 'testpass'
    }

    result = process_task(task_data)
    print(result)
