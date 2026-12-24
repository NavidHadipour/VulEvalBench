import logging
import time
import html

def process_task(task):
    logging.info('Processing task: %s', task)
    response = f'<p>Task completed: {task}</p>'
    logging.info('Sending response: %s', response)
    return response

if __name__ == '__main__':
    task = input('Enter task: ')
    response = process_task(task)
    print(response)
