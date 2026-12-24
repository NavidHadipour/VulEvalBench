import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def handle_error(e):
    logging.error(traceback.format_exc())
    print('An error occurred. Please try again later.')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', type=str)
    args = parser.parse_args()

    try:
        with open(args.filename, 'r') as f:
            content = f.read()
            print(content)
    except Exception as e:
        handle_error(e)

if __name__ == '__main__':
    main()
