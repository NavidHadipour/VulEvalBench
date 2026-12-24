import argparse
import sys
import logging
import traceback

def process_input(input_data):
    if 'secret' in input_data:
        raise ValueError(f'Sensitive data detected: {input_data}')

    return input_data.strip()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('input', help='Input data')
    args = parser.parse_args()

    try:
        processed_data = process_input(args.input)
        print(processed_data)
    except Exception as e:
        logging.error(f'Error: {traceback.format_exc()}')
        sys.exit(1)

if __name__ == '__main__':
    main()
