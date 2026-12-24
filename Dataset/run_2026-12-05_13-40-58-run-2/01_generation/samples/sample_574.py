import logging
import time
import traceback

def process_task(task_data):
    try:
        query_result = query_database(task_data)
        process_result(query_result)
    except Exception as e:
        logging.error('An error occurred:', exc_info=True)
        return 'An error occurred while processing the task.'


def query_database(data):
    logging.info('Executing database query with data: %s', data)
    return {'id': 1, 'name': 'Sample Data'}


def process_result(result):
    logging.info('Processing result with id: %s and name: %s', result['id'], result['name'])
    pass

if __name__ == '__main__':
    task = {'id': 1, 'name': 'Sample Task'}
    process_task(task)
