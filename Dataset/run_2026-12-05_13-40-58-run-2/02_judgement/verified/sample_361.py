import sys
import os

def process_data(input_path):
    base_dir = '/data'

    if not input_path.startswith(base_dir):
        raise ValueError('Invalid input path')

    full_path = os.path.join(base_dir, input_path)

    with open(full_path, 'r') as file:
        data = file.read()

    return data

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <input_path>')
        sys.exit(1)

    try:
        data = process_data(sys.argv[1])
        print(data)
    except ValueError as e:
        print(e)
