import logging
import time
import html

log = logging.getLogger()

def process_task(task):
    log.info(f'Processing task: {task}')
    output = f'<h1>Hello, {task}</h1>'
    return output

if __name__ == '__main__':
    task = 'John Doe'
    result = process_task(task)
    print(result)
