import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def process_task(task):
    try:
        logging.info(f'Processing task: {task}')
        results = query_database(task)
        logging.info(f'Query results: {results}')

        process_results(results)

        logging.info('Task processed successfully.')

    except Exception as e:
        logging.error(f'Error processing task: {e}')
        logging.error(f'Error details: {str(e)}')

def query_database(query):
    return [f'Result {i}' for i in range(5)]

def process_results(results):
    for result in results:
        logging.info(f'Processing result: {result}')
