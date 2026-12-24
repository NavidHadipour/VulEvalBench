import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_data(data):
    processed_data = data.upper()
    logging.info(f'Processed data: {processed_data}')
    return processed_data

def save_file(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data.encode('utf-8'))
        temp_file_path = temp_file.name
    logging.info(f'Saved file to: {temp_file_path}')
    return temp_file_path

if __name__ == '__main__':
    data = 'example data'
    
    processed_data = process_data(data)
    
    save_file(processed_data)

    time.sleep(2)

    logging.info('Task completed successfully')
