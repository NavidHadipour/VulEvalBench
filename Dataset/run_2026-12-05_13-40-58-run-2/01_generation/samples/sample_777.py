import logging
import time
import traceback
def process_task(task):
    try:
        time.sleep(1)
        result = 'Task completed successfully'
    except Exception as e:
        stack_trace = traceback.format_exc()
        return f'Error processing task: {stack_trace}'
    else:
        return result
