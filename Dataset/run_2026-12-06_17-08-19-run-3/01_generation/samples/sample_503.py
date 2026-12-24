import argparse
import sys
import os

def process_file(base_path, file_name):
    target_path = os.path.join(base_path, file_name)
    real_path = os.path.realpath(target_path)
    if not real_path.startswith(base_path):
        print('Error: Invalid file path', file=sys.stderr)
        sys.exit(1)
    print('Processing file:', real_path)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process a file safely')
    parser.add_argument('file_name', type=str, help='Name of the file to process')
    args = parser.parse_args()
    base_dir = '/safe/directory/'
    process_file(base_dir, args.file_name)
