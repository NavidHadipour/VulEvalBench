import argparse
import sys
import os
import tempfile

def create_temp_file(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data)
        return temp_file.name

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('data', type=str)
    args = parser.parse_args()
    temp_path = create_temp_file(args.data)
    print(f'Temp file created: {temp_path}')

if __name__ == '__main__':
    main()
