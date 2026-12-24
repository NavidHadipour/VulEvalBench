import logging
import time
import traceback

logging.basicConfig(filename='task.log', level=logging.ERROR)

def process_task(data):
    try:
        result = query_database(data)
        logging.info('Task completed successfully with result: %s', result)
        return 'Task completed successfully'
    except Exception as e:
        logging.error('Task failed: %s', str(e), exc_info=True)
        return 'Task failed'


def query_database(query):
    time.sleep(2)
    if query == 'error_query':
        raise ValueError('Database error occurred')
    return 'Database query result'

if __name__ == '__main__':
    data = 'error_query'
    response = process_task(data)
    print(response)
