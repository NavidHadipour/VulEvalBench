import argparse
import sys
import os

def main(argv):
    parser = argparse.ArgumentParser(description='Process a file')
    parser.add_argument('file', type=str, help='Path to the file')
    args = parser.parse_args()
    try:
        with open(args.file, 'r') as file:
            contents = file.read()
        print(contents)
    except Exception as e:
        print(f'Error: {e}')
if __name__ == '__main__':
    main(sys.argv[1:])
