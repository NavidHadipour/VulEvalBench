import argparse
import sys
import logging
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', type=str)
    args = parser.parse_args()
    try:
        with open(args.filename, 'r') as f:
            content = f.read()
            print(content)
    except Exception as e:
        logging.error(f'Error reading file: {e}')
        print('Failed to read file')
if __name__ == '__main__':
    main()
