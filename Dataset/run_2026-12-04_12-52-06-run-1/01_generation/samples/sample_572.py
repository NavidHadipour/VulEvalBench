import logging
import time
import os
import tempfile

def process_file(input_path):
    logging.info(f'Processing file: {input_path}')

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file_path = temp_file.name

        with open(input_path, 'r') as input_file:
            for line in input_file:
                temp_file.write(line)

        logging.info(f'File processing completed: {temp_file_path}')

    time.sleep(2)

    os.remove(temp_file_path)

    logging.info(f'File processing finished: {temp_file_path}')

if __name__ == '__main__':
    input_path = 'example.txt'
    process_file(input_path)
