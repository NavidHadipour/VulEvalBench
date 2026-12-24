import argparse
import sys
import os
import tempfile

def write_temp_file(content):
    with tempfile.NamedTemporaryFile(delete=False) as temp:
        temp.write(content.encode())
        temp_path = temp.name
    return temp_path

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Write content to a temporary file.')
    parser.add_argument('content', type=str, help='Content to write to the file')
    args = parser.parse_args()

    temp_path = write_temp_file(args.content)
    print(f'Content written to {temp_path}')
