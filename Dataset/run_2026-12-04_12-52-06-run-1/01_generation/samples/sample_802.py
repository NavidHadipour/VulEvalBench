import logging
import time
import os
import tempfile

log = logging.getLogger(__name__)

def process_data(data):
    log.info('Processing data: %s', data)

    time.sleep(2)

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data.encode('utf-8'))
        temp_file.flush()
        log.info('Temporary file created: %s', temp_file.name)

    with open(temp_file.name, 'r') as file:
        processed_data = file.read()
        log.info('Processed data from temporary file: %s', processed_data)

    os.remove(temp_file.name)
    log.info('Temporary file removed: %s', temp_file.name)

if __name__ == '__main__':
    log.setLevel(logging.INFO)
    process_data('example data')
