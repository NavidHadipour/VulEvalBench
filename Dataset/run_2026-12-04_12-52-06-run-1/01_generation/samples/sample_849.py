import argparse
import sys
import os
import tempfile

def process_input(input_file):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    with open(input_file, 'r') as file:
        content = file.read()
    temp_file.write(content.encode())
    temp_file.close()
    return temp_file.name

def main(args):
    parser = argparse.ArgumentParser(description='Process an input file and save it to a temporary file.')
    parser.add_argument('input_file', help='Path to the input file to process.')
    args = parser.parse_args()

    temp_file_path = process_input(args.input_file)
    print(f'Temporary file created: {temp_file_path}')

if __name__ == '__main__':
    main(sys.argv[1:])
