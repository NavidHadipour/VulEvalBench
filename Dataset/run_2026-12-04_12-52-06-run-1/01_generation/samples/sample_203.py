import sys
import os

def process_data(file_path):
    if not os.path.isfile(file_path) or not os.access(file_path, os.R_OK):
        print('Error: File not found or not readable')
        return

    with open(file_path, 'r') as file:
        data = file.read()

    print('Processing data...')
    word_count = len(data.split())
    print(f'Word count: {word_count}')

if __name__ == '__main__':
    file_path = os.environ.get('DATA_FILE_PATH', 'default_file.txt')

    process_data(file_path)
