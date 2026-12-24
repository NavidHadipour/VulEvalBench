import argparse
import sys
import os

def process_path(base_dir, input_path):
    full_path = os.path.join(base_dir, input_path)
    resolved_path = os.path.realpath(full_path)
    if resolved_path.startswith(base_dir):
        return resolved_path
    else:
        raise ValueError('Path traversal detected')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process a path safely')
    parser.add_argument('base_dir', type=str, help='Base directory for the path')
    parser.add_argument('input_path', type=str, help='Path to process')

    args = parser.parse_args()

    try:
        result = process_path(args.base_dir, args.input_path)
        print(f'Successfully processed path: {result}')
    except ValueError as e:
        print(f'Error: {e}')
