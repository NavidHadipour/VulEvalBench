import logging
def process_task(task_data):
    logging.info('Processing task %s', task_data)
    message = task_data['message']
    response = f'<p>{message}</p>'
    logging.info('Task processed: %s', response)
    return response
