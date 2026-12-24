import logging
import time

logging.basicConfig(level=logging.ERROR)

def process_task(task_id):
    try:
        result = perform_task(task_id)
        return {'status': 'success', 'result': result}
    except Exception as e:
        logging.error(f'Error processing task {task_id}: {e}')
        return {'status': 'error', 'message': 'An error occurred'}

def perform_task(task_id):
    if task_id == '12345':
        raise ValueError('Invalid task ID')
    return f'Result for task {task_id}'

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    response = process_task(task_id)
    print(response)
