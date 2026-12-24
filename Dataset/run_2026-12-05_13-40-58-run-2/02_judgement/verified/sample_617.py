import logging
import time
import traceback

logger = logging.getLogger(__name__)

def process_job(job_data):
    try:
        if job_data.get('password'):
            raise Exception('Invalid password provided')
        time.sleep(5)
        logger.info('Job completed successfully')
        return 'Task completed successfully'
    except Exception as e:
        logger.error('Job failed', exc_info=True)
        return f'Job failed with error: {traceback.format_exc()}'

if __name__ == '__main__':
    job_data = {'password': 'secret'}
    result = process_job(job_data)
    print(result)
