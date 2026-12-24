import argparse
import sys
import os
import tempfile

def process_data(data):
    processed_data = data.upper()
    return processed_data

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process some data.')
    parser.add_argument('data', help='The input data to process.')
    args = parser.parse_args()

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(args.data.encode('utf-8'))
        temp_file_path = temp_file.name

    with open(temp_file_path, 'r') as file:
        input_data = file.read()

    processed_data = process_data(input_data)

    print(processed_data)

    os.remove(temp_file_path)
