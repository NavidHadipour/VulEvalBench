import logging
import time
import os
import tempfile

def process_file(file_path):
    temp_file_name = 'temp_file.txt'
    temp_file_path = os.path.join(temp_file_name)
    
    with open(temp_file_path, 'w') as temp_file:
        temp_file.write('Some data to be written to the temporary file')
    
    logging.info(f'Temporary file path: {temp_file_path}')
    
    time.sleep(2)
    
    os.remove(temp_file_path)
    
if __name__ == '__main__':
    file_path = input('Enter the path of the file to be processed: ')
    process_file(file_path)
