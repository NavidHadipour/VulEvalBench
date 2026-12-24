import argparse
import sys
import os
import tempfile

def process_input(input_file):
    with open(input_file, 'r') as file:
        data = file.read()

    processed_data = data.upper()

    with tempfile.NamedTemporaryFile(delete=False, suffix='.tmp') as temp_file:
        temp_file.write(processed_data.encode('utf-8'))
        temp_file.flush()
        temp_file_path = temp_file.name

    print(temp_file_path)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process input file and write to a temporary file')
    parser.add_argument('input_file', help='Path to the input file')
    args = parser.parse_args()

    process_input(args.input_file)
