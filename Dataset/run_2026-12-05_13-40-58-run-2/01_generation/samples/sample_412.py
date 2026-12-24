import argparse
import sys
import logging
import traceback

def process_args(args):
    try:
        result = calculate(args.input)
        print(f'Result: {result}')
    except Exception as e:
        logging.error(f'Error: {e}, Traceback: {traceback.format_exc()}')

def calculate(value):
    if value == 'secret':
        raise ValueError('Invalid input: secret')
    return value * 2

if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)

    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('input', type=str, help='Input value to process')
    args = parser.parse_args()

    process_args(args)
