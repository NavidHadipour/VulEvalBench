import logging
import time
import html
def process_task(task_data):
    task_id = task_data['id']
    user_input = task_data['user_input']
    if user_input:
        logging.info(f'Processing task {task_id} with input: {user_input}')
        response = f'<html><body><h1>Task {task_id}</h1><p>User Input: {user_input}</p></body></html>'
        logging.info('Task processed successfully')
        return response
    else:
        logging.warning(f'Task {task_id} skipped: no input provided')
        return None
