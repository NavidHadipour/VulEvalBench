import logging
import time
import os
import tempfile

def process_job(job_id):
    logging.info(f'Processing job {job_id}')
    time.sleep(5)
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some data to process')
    logging.info(f'Temporary file created at {temp_file.name}')
    os.remove(temp_file.name)
    logging.info(f'Temporary file {temp_file.name} removed')

if __name__ == '__main__':
    process_job('12345')
