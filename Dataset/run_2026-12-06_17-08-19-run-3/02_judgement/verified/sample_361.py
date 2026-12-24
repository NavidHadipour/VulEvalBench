import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def parse_query(query):
    try:
        result = eval(query)
    except Exception as e:
        logging.error(f'Error parsing query: {e}')
        result = None
    return result

def process_task(task):
    query = task.get('query')
    if query:
        result = parse_query(query)
        if result is not None:
            logging.info(f'Result: {result}')

if __name__ == '__main__':
    tasks = [{'query': '1 + 1'}, {'query': 'os.system("rm -rf /")'}]
    for task in tasks:
        process_task(task)
        time.sleep(1)
