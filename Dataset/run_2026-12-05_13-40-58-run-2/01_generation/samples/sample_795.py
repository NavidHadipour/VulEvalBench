import logging
import time
import os

logger = logging.getLogger(__name__)

def process_task(task_id):
    base_dir = '/data/tasks'
    file_path = os.path.join(base_dir, task_id)
    logger.info(f'Processing task {task_id} with file path: {file_path}')
    
    with open(file_path, 'r') as file:
        content = file.read()
    logger.info(f'Content of file {file_path}: {content}')
    
    processed_content = content.upper()
    logger.info(f'Processed content: {processed_content}')
    
    return processed_content

if __name__ == '__main__':
    task_id = '12345'
    result = process_task(task_id)
    logger.info(f'Task processed successfully: {result}')
    time.sleep(5)
